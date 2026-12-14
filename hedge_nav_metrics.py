"""Evaluate an underlying NAV and a hedged strategy NAV on a common timeline.

All NAV inputs are positive, cash-flow-adjusted total-return series. Returns
and costs use decimal units. Horizons count observations in the supplied
trading-session calendar. The default hedge measure is the difference of
the two same-interval simple returns. It is an active return, not the return
on an independently funded hedge account.

See Hedge_NAV_Analysis.ipynb and README_ja.md for formulas and examples.
Only numpy and pandas are required for calculations. Plotting imports
matplotlib lazily. No data are downloaded or modified in place.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field, replace
from numbers import Integral, Real
from typing import Any, Mapping, Sequence

import numpy as np
import pandas as pd
from numpy.lib.stride_tricks import sliding_window_view

# Numerical estimators (included here to keep this module standalone).
from numbers import Integral, Real
from statistics import NormalDist
from typing import Any

import numpy as np
import pandas as pd


def _validate_probability(value: float, name: str, *, allow_zero: bool) -> float:
    """Validate a finite real probability strictly below one."""
    if isinstance(value, (bool, np.bool_)) or not isinstance(value, Real):
        raise ValueError(f"{name} must be a finite real number.")
    result = float(value)
    lower_ok = result >= 0.0 if allow_zero else result > 0.0
    if not np.isfinite(result) or not lower_ok or result >= 1.0:
        interval = "[0, 1)" if allow_zero else "(0, 1)"
        raise ValueError(f"{name} must be in {interval}.")
    return result


def empirical_expected_shortfall(values: Any, confidence: float = 0.95) -> float:
    """Return the exact fractional upper-tail mean of a finite sample.

    Parameters
    ----------
    values
        One-dimensional real loss observations.  NaN and both infinities are
        omitted.  A pandas Series with a nullable numeric dtype is supported.
    confidence
        Tail cutoff in ``[0, 1)``.  The upper tail has empirical probability
        ``1 - confidence``.  Zero therefore returns the full-sample mean.

    Notes
    -----
    For ``n`` finite observations, write ``m = n * (1 - confidence)`` and
    ``k = floor(m)``.  Sum the ``k`` largest losses and ``m - k`` times the next
    largest loss, then divide by ``m``.  This gives fractional mass to the
    boundary observation and handles ties without enlarging the tail.  A tail
    smaller than one observation has expected shortfall equal to the maximum.
    An empty finite sample returns ``float('nan')``.

    Raises
    ------
    ValueError
        If the confidence is invalid or the observations cannot be represented
        as a one-dimensional real numeric array.
    """
    confidence = _validate_probability(confidence, "confidence", allow_zero=True)
    try:
        raw = np.asarray(values)
        if raw.ndim != 1 or np.iscomplexobj(raw) or raw.dtype.kind in {"M", "m"}:
            raise ValueError("values must be a one-dimensional real numeric array.")
        if isinstance(values, pd.Series):
            array = values.to_numpy(dtype=np.float64, na_value=np.nan)
        else:
            array = np.asarray(values, dtype=np.float64)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError("values must be a one-dimensional real numeric array.") from exc

    ordered = np.sort(array[np.isfinite(array)])[::-1]
    n = ordered.size
    if n == 0:
        return float("nan")
    mass = float(n) * (1.0 - confidence)
    whole = int(np.floor(mass))
    if whole == 0:
        return float(ordered[0])
    fraction = mass - whole
    included = whole + int(fraction > 0.0 and whole < n)
    scale = float(np.max(np.abs(ordered[:included])))
    if scale == 0.0:
        return 0.0
    total = float(np.sum(ordered[:whole] / scale))
    if fraction > 0.0 and whole < n:
        total += fraction * float(ordered[whole] / scale)
    # Normalizing first avoids overflow when several losses are near float max.
    return float(np.clip(total / mass, -1.0, 1.0) * scale)


def _validate_integer(value: int, name: str, minimum: int) -> int:
    if isinstance(value, (bool, np.bool_)) or not isinstance(value, Integral):
        raise ValueError(f"{name} must be an integer greater than or equal to {minimum}.")
    if value < minimum:
        raise ValueError(f"{name} must be an integer greater than or equal to {minimum}.")
    return int(value)


def _paired_return_arrays(x: pd.Series, y: pd.Series) -> tuple[np.ndarray, np.ndarray]:
    """Validate chronology and numeric types, then drop nonfinite pairs."""
    for name, series in (("x", x), ("y", y)):
        if not isinstance(series, pd.Series):
            raise ValueError(f"{name} must be a pandas Series.")
        if (
            not pd.api.types.is_numeric_dtype(series.dtype)
            or pd.api.types.is_bool_dtype(series.dtype)
            or pd.api.types.is_complex_dtype(series.dtype)
        ):
            raise ValueError(f"{name} must have a real numeric dtype.")
        if not isinstance(series.index, pd.DatetimeIndex):
            raise ValueError(f"{name} must have a DatetimeIndex.")
        if series.index.hasnans or not series.index.is_unique:
            raise ValueError(f"{name}'s DatetimeIndex must contain unique, nonmissing dates.")
        if not series.index.is_monotonic_increasing:
            raise ValueError(f"{name}'s DatetimeIndex must be sorted in increasing order.")
    if not x.index.equals(y.index):
        raise ValueError("x and y must have the same DatetimeIndex, including timezone.")
    try:
        x_array = x.to_numpy(dtype=np.float64, na_value=np.nan)
        y_array = y.to_numpy(dtype=np.float64, na_value=np.nan)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError("x and y must be convertible to real floating-point arrays.") from exc
    finite = np.isfinite(x_array) & np.isfinite(y_array)
    return x_array[finite], y_array[finite]


def _empty_convexity_result(
    nobs: int, n_negative: int, n_nonnegative: int, hac_lags: int
) -> dict[str, Any]:
    result: dict[str, Any] = {
        "nobs": nobs,
        "n_negative": n_negative,
        "n_nonnegative": n_nonnegative,
        "r_squared": float("nan"),
        "condition_number": float("nan"),
        "rank": 0,
        "hac_lags": hac_lags,
        "status": "insufficient_observations",
    }
    for name in ("alpha", "beta", "gamma_down", "gamma_up"):
        for suffix in ("", "_se", "_ci_low", "_ci_high"):
            result[name + suffix] = float("nan")
    return result


def fit_downside_convexity(
    x: pd.Series,
    y: pd.Series,
    *,
    hac_lags: int = 0,
    min_observations: int = 30,
    min_each_sign: int = 5,
    ci_level: float = 0.95,
) -> dict[str, Any]:
    """Fit a piecewise quadratic return regression with Bartlett HAC errors.

    The model, in the original decimal-return units, is

    ``y = alpha + beta*x + 0.5*gamma_down*x**2*I(x<0)``
    ``    + 0.5*gamma_up*x**2*I(x>=0) + residual``.

    Both inputs must be real numeric pandas Series with identical, increasing,
    unique DatetimeIndex values.  NaN and infinite values are dropped together
    across the pair.  HAC lags count the remaining observations, not calendar
    days.  Requested lags are capped at ``nobs - 1``.  The returned ``hac_lags``
    is the number actually used.  Values of zero for x count as nonnegative.

    The four design columns are scaled to unit root-mean-square before SVD.
    ``rank`` and ``condition_number`` refer to this scaled design.  Coefficients,
    standard errors, and confidence intervals are transformed back to the
    original units.  The Newey-West covariance uses Bartlett weights
    ``1 - lag/(hac_lags + 1)`` and the small-sample correction ``n/(n - 4)``.
    Thus ``hac_lags=0`` gives the HC1 heteroskedasticity-robust covariance.
    Confidence intervals use standard normal critical values.

    Returns
    -------
    dict
        Contains counts, fit diagnostics, ``status``, and the four coefficients
        with ``_se``, ``_ci_low``, and ``_ci_high`` fields.  Successful estimation
        has status ``"ok"``.  Unavailable coefficient fields remain NaN for
        ``"insufficient_observations"``, ``"insufficient_sign_observations"``,
        ``"rank_deficient"``, or ``"numerical_failure"``.  At least five complete
        observations are needed regardless of ``min_observations``.  R-squared
        is NaN for a constant dependent variable, where it is undefined.

    Raises
    ------
    ValueError
        For invalid input types, indices, or parameter values.  These are
        programming/input errors, distinguished from an unestimable sample.
    """
    hac_lags = _validate_integer(hac_lags, "hac_lags", 0)
    min_observations = _validate_integer(min_observations, "min_observations", 1)
    min_each_sign = _validate_integer(min_each_sign, "min_each_sign", 0)
    ci_level = _validate_probability(ci_level, "ci_level", allow_zero=False)
    x_array, y_array = _paired_return_arrays(x, y)
    nobs = int(x_array.size)
    n_negative = int(np.count_nonzero(x_array < 0.0))
    n_nonnegative = nobs - n_negative
    used_lags = min(hac_lags, max(nobs - 1, 0))
    result = _empty_convexity_result(nobs, n_negative, n_nonnegative, used_lags)
    n_parameters = 4
    if nobs < max(min_observations, n_parameters + 1):
        return result
    if min(n_negative, n_nonnegative) < min_each_sign:
        result["status"] = "insufficient_sign_observations"
        return result

    try:
        with np.errstate(over="raise", invalid="raise", divide="raise"):
            # Build bounded columns before squaring to avoid overflow in x**2.
            x_reference = float(np.max(np.abs(x_array))) or 1.0
            x_unit = x_array / x_reference
            quadratic = 0.5 * np.square(x_unit)
            design = np.column_stack(
                (np.ones(nobs), x_unit, quadratic * (x_array < 0.0), quadratic * (x_array >= 0.0))
            )
            column_scale = np.sqrt(np.mean(np.square(design), axis=0))
            column_scale[column_scale == 0.0] = 1.0
            scaled_design = design / column_scale
            u, singular_values, vt = np.linalg.svd(scaled_design, full_matrices=False)
            tolerance = np.finfo(float).eps * max(scaled_design.shape) * singular_values[0]
            rank = int(np.count_nonzero(singular_values > tolerance))
            result["rank"] = rank
            result["condition_number"] = (
                float(singular_values[0] / singular_values[-1])
                if singular_values[-1] > 0.0
                else float("inf")
            )
            if rank < n_parameters:
                result["status"] = "rank_deficient"
                return result

            y_reference = float(np.max(np.abs(y_array))) or 1.0
            y_unit = y_array / y_reference
            coefficients_unit = vt.T @ ((u.T @ y_unit) / singular_values)
            residuals = y_unit - scaled_design @ coefficients_unit
            scores = scaled_design * residuals[:, None]
            meat = scores.T @ scores
            for lag in range(1, used_lags + 1):
                weight = 1.0 - lag / (used_lags + 1.0)
                lag_product = scores[lag:].T @ scores[:-lag]
                meat += weight * (lag_product + lag_product.T)
            bread = (vt.T / np.square(singular_values)) @ vt
            covariance = (nobs / (nobs - n_parameters)) * (bread @ meat @ bread)
            covariance = 0.5 * (covariance + covariance.T)
            if not np.all(np.isfinite(covariance)):
                result["status"] = "numerical_failure"
                return result
            diagonal = np.diag(covariance)
            diagonal_tolerance = 100.0 * np.finfo(float).eps * max(
                float(np.max(np.abs(covariance))), np.finfo(float).tiny
            )
            if np.any(diagonal < -diagonal_tolerance):
                result["status"] = "numerical_failure"
                return result
            standard_errors_unit = np.sqrt(np.maximum(diagonal, 0.0))

            coefficients = coefficients_unit * y_reference / column_scale
            standard_errors = standard_errors_unit * y_reference / column_scale
            coefficients[1:] /= x_reference
            standard_errors[1:] /= x_reference
            coefficients[2:] /= x_reference
            standard_errors[2:] /= x_reference
            critical_value = -NormalDist().inv_cdf((1.0 - ci_level) / 2.0)
            ci_low = coefficients - critical_value * standard_errors
            ci_high = coefficients + critical_value * standard_errors
            if not all(np.all(np.isfinite(a)) for a in (coefficients, standard_errors, ci_low, ci_high)):
                result["status"] = "numerical_failure"
                return result
            centered_y = y_unit - np.mean(y_unit)
            total_sum_squares = float(centered_y @ centered_y)
            residual_sum_squares = float(residuals @ residuals)
            r_squared = (
                1.0 - residual_sum_squares / total_sum_squares
                if total_sum_squares > 0.0 and np.any(y_array != y_array[0])
                else float("nan")
            )
    except (np.linalg.LinAlgError, FloatingPointError, OverflowError):
        result["status"] = "numerical_failure"
        return result

    for i, name in enumerate(("alpha", "beta", "gamma_down", "gamma_up")):
        result[name] = float(coefficients[i])
        result[name + "_se"] = float(standard_errors[i])
        result[name + "_ci_low"] = float(ci_low[i])
        result[name + "_ci_high"] = float(ci_high[i])
    result["r_squared"] = float(r_squared)
    result["status"] = "ok"
    return result

__version__ = "1.0.0"


@dataclass(frozen=True)
class HedgeConfig:
    """Calculation choices. Optional constraints affect eligibility, not metrics.

    ``alignment='strict'`` requires identical dates and complete observations.
    ``'common'`` trims to the shared date span, keeps missing dates on the union
    calendar, and excludes every return/MDD window containing a missing NAV.
    Both inputs missing the same trading day can only be detected if the caller
    supplies ``sessions`` to the analysis function.

    The ``sigma`` tail is R_B,h < -tail_sigma * sample_std(R_B,h). It is a
    full-sample, retrospective descriptive threshold. The ``quantile`` and
    ``fixed`` methods select R_B,h <= threshold and R_B,h < 0. A fixed threshold
    is a negative decimal return, supplied as a scalar or a mapping per horizon.

    In the absence of an external normal_mask, a normal day lies outside the
    UNION of all selected tail windows, including the daily returns inside each
    window. This classification is retrospective and is not a trading signal.

    Short/long groups default to horizons <= 5 / >= 63. If these leave a group
    empty, the smallest / largest available distinct horizon is used. Within
    each group, horizon_weights are normalized. Default weights are equal.
    """

    horizons: tuple[int, ...] = (1, 5, 21, 63, 126)
    horizon_weights: Mapping[int, float] | None = None
    short_horizons: tuple[int, ...] | None = None
    long_horizons: tuple[int, ...] | None = None
    short_weight_bounds: tuple[float, float] = (0.25, 0.75)
    annualization: float = 252.0
    alignment: str = "strict"
    hedge_basis: str = "return_difference"
    overlap: bool = True
    tail_method: str = "sigma"
    tail_sigma: float = 1.0
    tail_quantile: float = 0.05
    tail_thresholds: float | Mapping[int, float] | None = None
    min_tail_observations: int = 1
    tail_warning_count: int = 20
    ced_confidence: float = 0.95
    carry_method: str = "normal"
    cost_floor: float = 1e-8
    normal_wait_years: float = 2.0
    min_ddc: float | None = None
    carry_budget: float | None = None
    regression_min_observations: int = 30
    regression_min_each_sign: int = 5
    hac_lags: int | Mapping[int, int] | None = None
    confidence_level: float = 0.95
    reference_losses: float | Mapping[int, float] | None = None
    episode_min_depth: float = 0.05
    episode_short_max: int = 21
    episode_long_min: int = 63


@dataclass
class HedgeEvaluation:
    """Calculation tables, event observations and transparent diagnostics."""

    summary: pd.Series
    horizons: pd.DataFrame
    carry: pd.DataFrame
    convexity: pd.DataFrame
    cost_protection: pd.DataFrame
    daily: pd.DataFrame
    nav: pd.DataFrame
    tail_windows: dict[int, pd.DataFrame]
    drawdown_windows: dict[int, pd.DataFrame]
    episodes: pd.DataFrame
    diagnostics: dict[str, Any]
    config: HedgeConfig


def _integer(value: Any, name: str, minimum: int = 1) -> int:
    if isinstance(value, (bool, np.bool_)) or not isinstance(value, Integral) or value < minimum:
        raise ValueError(f"{name} must be an integer >= {minimum}.")
    return int(value)


def _finite_number(value: Any, name: str) -> float:
    if isinstance(value, (bool, np.bool_)) or not isinstance(value, Real) or not np.isfinite(value):
        raise ValueError(f"{name} must be a finite real number.")
    return float(value)


def _config_details(config: HedgeConfig) -> tuple[tuple[int, ...], pd.Series, tuple[int, ...], tuple[int, ...]]:
    if not isinstance(config, HedgeConfig):
        raise TypeError("config must be a HedgeConfig.")
    hs = tuple(_integer(h, "horizon") for h in config.horizons)
    if not hs or len(set(hs)) != len(hs):
        raise ValueError("horizons must be nonempty and unique.")
    hs = tuple(sorted(hs))
    if config.horizon_weights is None:
        weights = pd.Series(1.0 / len(hs), index=hs, dtype=float)
    else:
        if set(config.horizon_weights) != set(hs):
            raise ValueError("horizon_weights must contain exactly the horizons in config.")
        weights = pd.Series({h: _finite_number(config.horizon_weights[h], "weight") for h in hs})
        if (weights < 0).any() or weights.sum() <= 0:
            raise ValueError("Weights must be nonnegative with a positive sum.")
        weights /= weights.sum()
    short = tuple(config.short_horizons) if config.short_horizons is not None else tuple(h for h in hs if h <= 5)
    long = tuple(config.long_horizons) if config.long_horizons is not None else tuple(h for h in hs if h >= 63)
    if config.short_horizons is None and not short:
        short = (hs[0],)
    if config.long_horizons is None and not long:
        long = (hs[-1],) if hs[-1] not in short else ()
    if not long and config.short_horizons is None and config.long_horizons is None and len(hs) > 1:
        short, long = (hs[0],), (hs[-1],)
    for name, group in (("short_horizons", short), ("long_horizons", long)):
        for h in group:
            _integer(h, name)
        if len(set(group)) != len(group) or not set(group).issubset(hs):
            raise ValueError(f"{name} must contain unique configured horizons.")
    if set(short) & set(long):
        raise ValueError("Short and long groups must be disjoint.")
    if len(config.short_weight_bounds) != 2:
        raise ValueError("short_weight_bounds must contain two values.")
    lo, hi = (_finite_number(v, "short_weight_bounds") for v in config.short_weight_bounds)
    if not 0 <= lo <= hi <= 1:
        raise ValueError("Require 0 <= short weight lower <= upper <= 1.")
    if _finite_number(config.annualization, "annualization") <= 0:
        raise ValueError("annualization must be positive.")
    for name in ("cost_floor", "normal_wait_years"):
        if _finite_number(getattr(config, name), name) < 0:
            raise ValueError(f"{name} must be nonnegative.")
    for name in ("min_ddc", "carry_budget"):
        if getattr(config, name) is not None:
            _finite_number(getattr(config, name), name)
    if config.carry_budget is not None and config.carry_budget < 0:
        raise ValueError("carry_budget must be nonnegative.")
    if config.alignment not in {"strict", "common"}:
        raise ValueError("alignment must be 'strict' or 'common'.")
    if config.hedge_basis not in {"return_difference", "wealth_difference"}:
        raise ValueError("hedge_basis must be 'return_difference' or 'wealth_difference'.")
    if not isinstance(config.overlap, (bool, np.bool_)):
        raise ValueError("overlap must be boolean.")
    if config.tail_method not in {"sigma", "quantile", "fixed"}:
        raise ValueError("tail_method must be 'sigma', 'quantile' or 'fixed'.")
    if _finite_number(config.tail_sigma, "tail_sigma") <= 0:
        raise ValueError("tail_sigma must be positive.")
    if not 0 < _finite_number(config.tail_quantile, "tail_quantile") < 1:
        raise ValueError("tail_quantile must be in (0, 1).")
    if not 0 <= _finite_number(config.ced_confidence, "ced_confidence") < 1:
        raise ValueError("ced_confidence must be in [0, 1).")
    if not 0 < _finite_number(config.confidence_level, "confidence_level") < 1:
        raise ValueError("confidence_level must be in (0, 1).")
    if config.carry_method not in {"normal", "full", "up", "beta_adjusted_normal"}:
        raise ValueError("Unknown carry_method.")
    for name in ("min_tail_observations", "tail_warning_count", "regression_min_observations", "episode_short_max", "episode_long_min"):
        _integer(getattr(config, name), name)
    _integer(config.regression_min_each_sign, "regression_min_each_sign", 0)
    if not 0 <= _finite_number(config.episode_min_depth, "episode_min_depth") < 1:
        raise ValueError("episode_min_depth must be in [0, 1).")
    if config.episode_short_max >= config.episode_long_min:
        raise ValueError("episode_short_max must be smaller than episode_long_min.")
    for field_name in ("tail_thresholds", "reference_losses", "hac_lags"):
        value = getattr(config, field_name)
        if isinstance(value, Mapping) and set(value) != set(hs):
            raise ValueError(f"{field_name} must contain exactly the configured horizons.")
        vals = list(value.values()) if isinstance(value, Mapping) else ([] if value is None else [value])
        for v in vals:
            if field_name == "hac_lags":
                _integer(v, field_name, 0)
            elif field_name == "tail_thresholds" and not -1 <= _finite_number(v, field_name) < 0:
                raise ValueError("Fixed tail thresholds must be in [-1, 0).")
            elif field_name == "reference_losses" and not 0 < _finite_number(v, field_name) <= 1:
                raise ValueError("reference_losses must be in (0, 1].")
    if config.tail_method == "fixed" and config.tail_thresholds is None:
        raise ValueError("tail_thresholds is required for tail_method='fixed'.")
    return hs, weights, short, long


def _validate_nav(series: pd.Series, name: str) -> pd.Series:
    if not isinstance(series, pd.Series):
        raise TypeError(f"{name} must be a pd.Series.")
    if not isinstance(series.index, pd.DatetimeIndex):
        raise ValueError(f"{name} must have a DatetimeIndex.")
    idx = series.index
    if idx.hasnans or not idx.is_unique or not idx.is_monotonic_increasing:
        raise ValueError(f"{name} dates must be unique, nonmissing and sorted ascending.")
    if len(idx) < 2:
        raise ValueError(f"{name} must have at least two observations.")
    if idx.normalize().has_duplicates:
        raise ValueError(f"{name} contains multiple observations on one date. Supply daily NAVs.")
    if not pd.api.types.is_numeric_dtype(series.dtype) or pd.api.types.is_bool_dtype(series.dtype) or pd.api.types.is_complex_dtype(series.dtype):
        raise ValueError(f"{name} must have a real numeric dtype.")
    values = series.to_numpy(dtype=float, na_value=np.nan)
    if np.isinf(values).any() or (values[~np.isnan(values)] <= 0).any():
        raise ValueError(f"{name} must be strictly positive with no infinities. NaN handling depends on alignment.")
    return pd.Series(values.copy(), index=idx.copy(), name=name)


def _validate_sessions(sessions: pd.DatetimeIndex, timezone: Any) -> pd.DatetimeIndex:
    if not isinstance(sessions, pd.DatetimeIndex) or not sessions.is_unique or sessions.hasnans or not sessions.is_monotonic_increasing:
        raise ValueError("sessions must be a sorted unique DatetimeIndex.")
    if str(sessions.tz) != str(timezone) or sessions.normalize().has_duplicates:
        raise ValueError("sessions must use the input timezone and have one observation per date.")
    return sessions


def prepare_navs(
    underlying_nav: pd.Series,
    strategy_nav: pd.Series,
    *,
    alignment: str = "strict",
    sessions: pd.DatetimeIndex | None = None,
) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Align positive NAVs and rebase each to one at the first common date.

    No forward fill, calendar-day resampling, or interpolation is performed.
    The union calendar preserves an internally missing observation. A supplied
    market calendar also detects a trading date missing from both inputs.
    """
    b = _validate_nav(underlying_nav, "underlying")
    p = _validate_nav(strategy_nav, "strategy")
    if str(b.index.tz) != str(p.index.tz):
        raise ValueError("Both NAV series must have the same timezone.")
    if alignment not in {"strict", "common"}:
        raise ValueError("alignment must be 'strict' or 'common'.")
    if alignment == "strict" and not b.index.equals(p.index):
        raise ValueError("NAV date indices differ. Align explicitly or choose alignment='common'.")
    start, end = max(b.index[0], p.index[0]), min(b.index[-1], p.index[-1])
    if start >= end:
        raise ValueError("The NAV series have no usable common date span.")
    observed = b.index.union(p.index).sort_values()
    observed = observed[(observed >= start) & (observed <= end)]
    if sessions is not None:
        calendar = _validate_sessions(sessions, b.index.tz)
        if not observed.isin(calendar).all():
            raise ValueError("Input observations lie outside the supplied sessions calendar.")
        grid = calendar[(calendar >= start) & (calendar <= end)]
    else:
        grid = observed
    nav = pd.concat([b.reindex(grid), p.reindex(grid)], axis=1)
    complete = nav.notna().all(axis=1)
    if alignment == "strict" and not complete.all():
        raise ValueError("Missing NAV observations. Supply complete data or use alignment='common'.")
    if complete.sum() < 2:
        raise ValueError("At least two dates with both NAV observations are needed.")
    first, last = nav.index[complete][0], nav.index[complete][-1]
    nav = nav.loc[first:last].copy()
    base = nav.iloc[0].copy()
    nav = nav.div(base, axis=1)
    gaps = nav.index.to_series().diff().dt.total_seconds().div(86400)
    diagnostics = {
        "alignment": alignment,
        "underlying_input_observations": len(b),
        "strategy_input_observations": len(p),
        "aligned_nav_observations": len(nav),
        "incomplete_nav_rows": int(nav.isna().any(axis=1).sum()),
        "start": nav.index[0], "end": nav.index[-1],
        "original_start_values": base.to_dict(),
        "calendar_supplied": sessions is not None,
        "median_calendar_days_between_rows": float(gaps.median()),
        "maximum_calendar_days_between_rows": float(gaps.max()),
    }
    return nav, diagnostics


def _map_value(value: Any, h: int) -> Any:
    return value[h] if isinstance(value, Mapping) else value


def _horizon_returns(nav: pd.DataFrame, h: int, basis: str, overlap: bool) -> pd.DataFrame:
    frame = pd.DataFrame(index=nav.index)
    frame["start"] = pd.Series(nav.index, index=nav.index).shift(h)
    frame["start_position"] = np.arange(len(nav)) - h
    frame["end_position"] = np.arange(len(nav))
    valid = nav.notna().all(axis=1).rolling(h + 1, min_periods=h + 1).sum().eq(h + 1)
    rb = nav["underlying"].div(nav["underlying"].shift(h)) - 1.0
    rp = nav["strategy"].div(nav["strategy"].shift(h)) - 1.0
    frame["underlying_return"] = rb.where(valid)
    frame["strategy_return"] = rp.where(valid)
    frame["active_return"] = (rp - rb).where(valid)
    overlay = (nav["strategy"].diff(h) - nav["underlying"].diff(h)) / nav["underlying"].shift(h)
    frame["wealth_difference_return"] = overlay.where(valid)
    frame["hedge_return"] = frame["active_return"] if basis == "return_difference" else frame["wealth_difference_return"]
    frame["valid"] = valid
    step = 1 if overlap else h
    return frame.iloc[h::step].copy()


def _tail_mask(returns: pd.Series, h: int, config: HedgeConfig) -> tuple[pd.Series, float]:
    finite = returns.dropna()
    if finite.empty:
        return pd.Series(False, index=returns.index), float("nan")
    if config.tail_method == "sigma":
        threshold = -config.tail_sigma * float(finite.std(ddof=1))
        mask = returns.lt(threshold)
    elif config.tail_method == "quantile":
        threshold = float(finite.quantile(config.tail_quantile))
        mask = returns.le(threshold)
    else:
        threshold = float(_map_value(config.tail_thresholds, h))
        mask = returns.le(threshold)
    return mask & returns.lt(0), threshold


def _interval_union(n: int, windows: Sequence[pd.DataFrame]) -> tuple[np.ndarray, int]:
    difference = np.zeros(n + 1, dtype=int)
    for window in windows:
        for a, b in window[["start_position", "end_position"]].itertuples(index=False, name=None):
            a, b = int(a) + 1, int(b)
            difference[a] += 1
            difference[b + 1] -= 1
    mask = np.cumsum(difference[:-1]) > 0
    clusters = int(np.count_nonzero(mask & ~np.r_[False, mask[:-1]]))
    return mask, clusters


def _cost_status(value: float, floor: float) -> str:
    if not np.isfinite(value):
        return "unavailable_cost"
    if value < -floor:
        return "positive_carry"
    if value <= floor:
        return "near_zero_cost"
    return "positive_cost"


def _ratio(numerator: float, cost: float, floor: float = 1e-8) -> float:
    if not np.isfinite(numerator) or not np.isfinite(cost) or cost <= floor:
        return float("nan")
    return float(numerator / cost)


def estimate_carry(
    underlying_returns: pd.Series,
    hedge_returns: pd.Series,
    normal_mask: pd.Series,
    *,
    annualization: float = 252.0,
    cost_floor: float = 1e-8,
) -> pd.DataFrame:
    """Return full, normal, up-market and beta-adjusted-normal costs.

    Costs are minus the arithmetic annualized average hedge/active return.
    Beta is an OLS slope with an intercept on all valid daily observations.
    The beta-adjusted daily value is y - beta*x, retaining the intercept.
    No costs already included in the strategy NAV are subtracted again.
    """
    if not underlying_returns.index.equals(hedge_returns.index) or not normal_mask.index.equals(hedge_returns.index):
        raise ValueError("Return series and normal_mask must have identical indices.")
    if not pd.api.types.is_bool_dtype(normal_mask.dtype) or normal_mask.isna().any():
        raise ValueError("normal_mask must contain complete boolean values.")
    if _finite_number(annualization, "annualization") <= 0 or _finite_number(cost_floor, "cost_floor") < 0:
        raise ValueError("Require positive annualization and nonnegative cost_floor.")
    underlying_returns = pd.Series(underlying_returns.to_numpy(dtype=float, na_value=np.nan), index=underlying_returns.index)
    hedge_returns = pd.Series(hedge_returns.to_numpy(dtype=float, na_value=np.nan), index=hedge_returns.index)
    data = pd.concat([underlying_returns.rename("x"), hedge_returns.rename("y")], axis=1)
    valid = np.isfinite(data).all(axis=1)
    x, y = data.loc[valid, "x"].to_numpy(), data.loc[valid, "y"].to_numpy()
    centered = x - x.mean() if len(x) else x
    beta = float(centered @ (y - y.mean()) / (centered @ centered)) if len(x) >= 2 and centered @ centered > 0 else float("nan")
    rows = []
    selectors = {"normal": valid & normal_mask, "full": valid, "up": valid & underlying_returns.gt(0), "beta_adjusted_normal": valid & normal_mask}
    for name, selector in selectors.items():
        values = hedge_returns.loc[selector]
        if name == "beta_adjusted_normal":
            values = values - beta * underlying_returns.loc[selector]
        values = values[np.isfinite(values)]
        mean = float(values.mean()) if len(values) else float("nan")
        cost = -annualization * mean
        rows.append({"method": name, "observations": len(values), "sample_fraction": len(values) / valid.sum() if valid.sum() else np.nan,
                     "mean_daily_hedge_return": mean, "annual_cost": cost, "annual_carry": -cost,
                     "daily_linear_beta": beta, "status": _cost_status(cost, cost_floor)})
    return pd.DataFrame(rows).set_index("method")


def rolling_max_drawdown(nav: pd.Series, horizon: int, *, overlap: bool = True) -> pd.Series:
    """Within-window relative MDD over h returns and h+1 NAV observations.

    The running peak resets to the first NAV of EVERY window. The peak is
    not carried in from earlier observations. A missing NAV invalidates the
    whole window. Returned MDDs are nonnegative losses.
    """
    s = _validate_nav(nav, "nav")
    h = _integer(horizon, "horizon")
    if not isinstance(overlap, (bool, np.bool_)):
        raise ValueError("overlap must be boolean.")
    step = 1 if overlap else h
    if len(s) <= h:
        return pd.Series([], index=s.index[:0], dtype=float, name="maximum_drawdown")
    windows = sliding_window_view(s.to_numpy(), h + 1)[::step]
    peak = np.maximum.accumulate(windows, axis=1)
    drawdowns = 1.0 - windows / peak
    values = np.max(drawdowns, axis=1)
    return pd.Series(values, index=s.index[h::step], name="maximum_drawdown")


def conditional_expected_drawdown(nav: pd.Series, horizon: int, *, confidence: float = 0.95, overlap: bool = True) -> float:
    """Exact fractional upper-tail mean of rolling within-window MDDs."""
    return empirical_expected_shortfall(rolling_max_drawdown(nav, horizon, overlap=overlap), confidence)


def cost_protection_ratios(underlying_returns: pd.Series, strategy_returns: pd.Series) -> dict[str, Any]:
    """S&P net Cost/Protection and Milliman HCP on SAME-interval returns.

    Four component means reproduce the positive/negative cost and protection
    decomposition. HCP = mean(max(B-P,0))/mean(max(P-B,0)), an all-market
    active-loss/active-gain ratio. Thus it is not a tail-only metric. The signed
    S&P ratio is reported when its denominator is nonzero, with a separate
    status for negative protection. Smaller HCP is better.
    """
    if not underlying_returns.index.equals(strategy_returns.index):
        raise ValueError("The return indices must match.")
    data = pd.concat([underlying_returns, strategy_returns], axis=1).replace([np.inf, -np.inf], np.nan).dropna()
    if data.empty:
        return {k: np.nan for k in ("cost", "negative_cost", "protection", "negative_protection", "net_cost", "net_protection", "cost_protection_ratio", "hcp_ratio")} | {"observations": 0, "status": "no_observations"}
    b, p = data.iloc[:, 0].to_numpy(), data.iloc[:, 1].to_numpy()
    cost = float(np.maximum(np.maximum(b, 0) - np.maximum(p, 0), 0).mean())
    negative_cost = float(np.maximum(np.maximum(p, 0) - np.maximum(b, 0), 0).mean())
    protection = float(np.maximum(np.minimum(p, 0) - b, 0).mean())
    negative_protection = float(np.maximum(np.minimum(b, 0) - p, 0).mean())
    net_cost, net_protection = cost - negative_cost, protection - negative_protection
    gain = protection + negative_cost
    loss = cost + negative_protection
    return {"observations": len(data), "cost": cost, "negative_cost": negative_cost,
            "protection": protection, "negative_protection": negative_protection,
            "net_cost": net_cost, "net_protection": net_protection,
            "cost_protection_ratio": net_cost / net_protection if abs(net_protection) > 1e-15 else np.nan,
            "hcp_ratio": loss / gain if gain > 1e-15 else (float("inf") if loss > 1e-15 else np.nan),
            "hcp_status": "ok" if gain > 1e-15 else ("no_positive_active_return" if loss > 1e-15 else "no_active_difference"),
            "status": "ok" if net_protection > 1e-15 else "nonpositive_net_protection"}


def _weighted_mean(values: pd.Series, weights: pd.Series) -> float:
    w = weights[weights > 0]
    if not len(w):
        return float("nan")
    x = values.reindex(w.index)
    if not np.isfinite(x.to_numpy(dtype=float)).all():
        return float("nan")
    return float(np.dot(x.to_numpy(dtype=float), w.to_numpy()) / w.sum())


def _combine_two(a: float, b: float, weight_a: float) -> float:
    if weight_a == 0:
        return float(b)
    if weight_a == 1:
        return float(a)
    return float(weight_a * a + (1 - weight_a) * b)


def aggregate_hedge_scores(horizon_table: pd.DataFrame, annual_cost: float, *, config: HedgeConfig | None = None) -> pd.Series:
    """Aggregate the five proposed scores, robust benefit and net protection.

    Missing metrics with positive weights make the corresponding score NaN.
    Weights are never silently reallocated to available horizons. Ratio scores
    require annual_cost > cost_floor. Net protection remains defined for zero
    or negative costs whenever the underlying benefit estimate is available.
    """
    cfg = config or HedgeConfig()
    hs, weights, short, long = _config_details(cfg)
    table = horizon_table.reindex(hs)
    columns = ("ddc", "tail_mean_hedge_return", "convexity_benefit_reference", "convexity_benefit_tail_mean", "ced_reduction")
    if not set(columns).issubset(table.columns):
        raise ValueError(f"horizon_table needs columns {columns}.")
    weighted = {key: _weighted_mean(table[key], weights) for key in columns}
    group_values = {}
    for name, group in (("short", short), ("long", long)):
        w = weights.reindex(group)
        group_values[f"{name}_benefit"] = _weighted_mean(table["tail_mean_hedge_return"], w)
        group_values[f"{name}_ddc"] = _weighted_mean(table["ddc"], w)
    low, high = cfg.short_weight_bounds
    endpoints = [_combine_two(group_values["short_benefit"], group_values["long_benefit"], w) for w in (low, high)]
    robust = float(min(endpoints)) if np.isfinite(endpoints).all() else float("nan")
    worst_weight = float(low if endpoints[0] <= endpoints[1] else high) if np.isfinite(endpoints).all() else np.nan
    required_hs = weights[weights > 0].index
    ddc_values = table.loc[required_hs, "ddc"]
    minimum_ddc = float(ddc_values.min()) if ddc_values.notna().all() else np.nan
    status = _cost_status(annual_cost, cfg.cost_floor)
    minimum_met = bool(minimum_ddc >= cfg.min_ddc) if cfg.min_ddc is not None and np.isfinite(minimum_ddc) else (True if cfg.min_ddc is None else False)
    short_ddc, long_ddc = group_values["short_ddc"], group_values["long_ddc"]
    if not np.isfinite([short_ddc, long_ddc]).all():
        profile = "unavailable"
    elif min(short_ddc, long_ddc) < 0:
        profile = "negative_protection"
    elif np.isclose(short_ddc, long_ddc, rtol=1e-8, atol=1e-10):
        profile = "balanced"
    else:
        profile = "short" if short_ddc > long_ddc else "long"
    scores = {
        "annual_cost": annual_cost, "annual_carry": -annual_cost,
        "cost_status": status, "weighted_ddc": weighted["ddc"],
        "ddc_per_carry": _ratio(weighted["ddc"], annual_cost, cfg.cost_floor),
        "ddc_per_1pct_cost": _ratio(0.01 * weighted["ddc"], annual_cost, cfg.cost_floor),
        "weighted_tail_benefit": weighted["tail_mean_hedge_return"],
        "tail_to_carry": _ratio(weighted["tail_mean_hedge_return"], annual_cost, cfg.cost_floor),
        **group_values,
        "robust_benefit": robust, "worst_short_weight": worst_weight,
        "robust_tail_to_carry": _ratio(robust, annual_cost, cfg.cost_floor),
        "weighted_convexity_benefit": weighted["convexity_benefit_reference"],
        "convexity_to_carry": _ratio(weighted["convexity_benefit_reference"], annual_cost, cfg.cost_floor),
        "convexity_tail_mean_to_carry": _ratio(weighted["convexity_benefit_tail_mean"], annual_cost, cfg.cost_floor),
        "weighted_ced_reduction": weighted["ced_reduction"],
        "ced_reduction_to_carry": _ratio(weighted["ced_reduction"], annual_cost, cfg.cost_floor),
        "net_robust_protection": robust if cfg.normal_wait_years == 0 else robust - cfg.normal_wait_years * annual_cost,
        "minimum_horizon_ddc": minimum_ddc, "meets_minimum_ddc": minimum_met,
        "cost_within_budget": bool(annual_cost <= cfg.carry_budget) if cfg.carry_budget is not None and np.isfinite(annual_cost) else pd.NA,
        "ddc_profile": profile,
        "eligible": bool(status == "positive_cost" and np.isfinite(robust) and minimum_met),
    }
    return pd.Series(scores, name="value")


def _episode_table(nav: pd.DataFrame, config: HedgeConfig) -> pd.DataFrame:
    columns = ["peak", "trough", "recovery", "depth", "decline_sessions", "underwater_sessions", "recovered", "speed", "underlying_return", "strategy_return", "hedge_return", "ddc", "hedge_return_at_recovery", "giveback_to_recovery", "complete_path"]
    b = nav["underlying"].to_numpy()
    records: list[dict[str, Any]] = []
    peak, trough, active = 0, 0, False

    def record(recovery: int | None) -> None:
        depth = 1 - b[trough] / b[peak]
        if depth < config.episode_min_depth:
            return
        end = recovery if recovery is not None else len(nav) - 1
        complete_path = bool(nav.iloc[peak:end + 1].notna().all().all())
        a, t = nav.iloc[peak], nav.iloc[trough]
        rb, rp = t["underlying"] / a["underlying"] - 1, t["strategy"] / a["strategy"] - 1
        def gain(last: int) -> float:
            z = nav.iloc[last]
            if config.hedge_basis == "return_difference":
                return float(z["strategy"] / a["strategy"] - z["underlying"] / a["underlying"])
            return float(((z["strategy"] - a["strategy"]) - (z["underlying"] - a["underlying"])) / a["underlying"])
        hedge = gain(trough) if complete_path else np.nan
        recovered_hedge = gain(recovery) if complete_path and recovery is not None else np.nan
        duration = trough - peak
        speed = "short" if duration <= config.episode_short_max else "long" if duration >= config.episode_long_min else "intermediate"
        records.append({"peak": nav.index[peak], "trough": nav.index[trough], "recovery": nav.index[recovery] if recovery is not None else pd.NaT,
                        "depth": depth, "decline_sessions": duration, "underwater_sessions": end - peak, "recovered": recovery is not None,
                        "speed": speed, "underlying_return": rb, "strategy_return": rp, "hedge_return": hedge,
                        "ddc": hedge / depth if depth else np.nan, "hedge_return_at_recovery": recovered_hedge,
                        "giveback_to_recovery": hedge - recovered_hedge, "complete_path": complete_path})

    for i in range(1, len(nav)):
        if not np.isfinite(b[i]):
            continue
        if b[i] >= b[peak]:
            if active:
                record(i)
            peak, trough, active = i, i, False
        else:
            active = True
            if b[i] < b[trough]:
                trough = i
    if active:
        record(None)
    return pd.DataFrame.from_records(records, columns=columns)


def evaluate_drawdown_episodes(underlying_nav: pd.Series, strategy_nav: pd.Series, *, config: HedgeConfig | None = None, sessions: pd.DatetimeIndex | None = None) -> pd.DataFrame:
    """Evaluate nonoverlapping benchmark peak/trough/recovery episodes.

    Speed refers to actual peak-to-trough duration. Recovery profits use the
    same starting peak as trough profits. Both are interval relative returns
    in the selected hedge_basis. An open drawdown retains recovery fields as
    missing. Missing price paths are flagged and hedge metrics are withheld.
    """
    cfg = config or HedgeConfig()
    _config_details(cfg)
    nav, _ = prepare_navs(underlying_nav, strategy_nav, alignment=cfg.alignment, sessions=sessions)
    return _episode_table(nav, cfg)


def analyze_hedge_nav(
    underlying_nav: pd.Series,
    strategy_nav: pd.Series,
    *,
    config: HedgeConfig | None = None,
    normal_mask: pd.Series | None = None,
    sessions: pd.DatetimeIndex | None = None,
) -> HedgeEvaluation:
    """Compute all proposed NAV-based hedge metrics with two daily Series.

    The default interval hedge benefit is P_t/P_(t-h) - B_t/B_(t-h). The
    optional wealth_difference basis uses [(p_t-p_(t-h))-(b_t-b_(t-h))]/b_(t-h)
    after normalizing both NAVs to equal initial capital. That alternative
    requires the additional interpretation of an unchanged benchmark sleeve.

    All returns include whatever expenses are already embedded in each NAV.
    Actual transaction-cost attribution, hypothetical strikes/maturities,
    counterfactual crash paths and alternate ladder start dates cannot be
    recovered from two NAV histories. Supply separately backtested NAVs to
    compare_hedge_strategies or evaluate_ladder_variants for those cases.
    """
    cfg = config or HedgeConfig()
    hs, weights, short_group, long_group = _config_details(cfg)
    nav, audit = prepare_navs(underlying_nav, strategy_nav, alignment=cfg.alignment, sessions=sessions)
    daily_base = _horizon_returns(nav, 1, cfg.hedge_basis, True)
    daily = daily_base[["underlying_return", "strategy_return", "active_return", "wealth_difference_return", "hedge_return"]].reindex(nav.index)
    windows, tail_windows, rows = {}, {}, []
    for h in hs:
        window = _horizon_returns(nav, h, cfg.hedge_basis, cfg.overlap)
        tail, threshold = _tail_mask(window["underlying_return"], h, cfg)
        window["is_tail"] = tail
        windows[h], tail_windows[h] = window, window.loc[tail].copy()
    crisis_array, n_crisis_clusters = _interval_union(len(nav), list(tail_windows.values()))
    valid_daily = np.isfinite(daily[["underlying_return", "hedge_return"]]).all(axis=1)
    if normal_mask is None:
        normal = pd.Series(~crisis_array, index=nav.index) & valid_daily
        normal_source = "outside_union_of_tail_windows"
    else:
        if not isinstance(normal_mask, pd.Series) or not isinstance(normal_mask.index, pd.DatetimeIndex) or not normal_mask.index.is_unique:
            raise ValueError("normal_mask must be a boolean Series with unique DatetimeIndex.")
        if not pd.api.types.is_bool_dtype(normal_mask.dtype) or normal_mask.isna().any():
            raise ValueError("normal_mask must contain only True/False with no missing values.")
        normal = normal_mask.reindex(nav.index)
        if normal.loc[valid_daily].isna().any():
            raise ValueError("normal_mask is missing dates with valid daily returns.")
        normal = normal.fillna(False).astype(bool) & valid_daily
        normal_source = "caller_supplied"
    daily["is_crisis"] = crisis_array
    daily["is_normal"] = normal
    carry = estimate_carry(daily["underlying_return"], daily["hedge_return"], normal, annualization=cfg.annualization, cost_floor=cfg.cost_floor)
    cost = float(carry.loc[cfg.carry_method, "annual_cost"])
    convexity_rows, cost_rows, drawdown_windows = [], [], {}
    notes = []
    for h in hs:
        window, tail = windows[h], tail_windows[h]
        valid = window.loc[window["valid"]]
        n_tail, n_valid = len(tail), len(valid)
        tail_ok = n_tail >= cfg.min_tail_observations
        mean_loss = -float(tail["underlying_return"].mean()) if tail_ok else np.nan
        benefit = float(tail["hedge_return"].mean()) if tail_ok else np.nan
        ddc = benefit / mean_loss if tail_ok and mean_loss > 0 else np.nan
        _, clusters = _interval_union(len(nav), [tail])
        tail_status = "ok" if n_tail >= cfg.tail_warning_count else "few_tail_observations" if tail_ok else "insufficient_tail_observations"
        if tail_status != "ok":
            notes.append(f"h={h}: {tail_status} ({n_tail} windows, {clusters} clusters).")
        if cfg.hac_lags is None:
            automatic = int(np.floor(4.0 * (max(n_valid, 1) / 100.0) ** (2.0 / 9.0)))
            hac = max(h - 1 if cfg.overlap else 0, automatic)
        else:
            hac = int(_map_value(cfg.hac_lags, h))
        fit = fit_downside_convexity(window["underlying_return"], window["hedge_return"], hac_lags=hac,
                                    min_observations=cfg.regression_min_observations, min_each_sign=cfg.regression_min_each_sign,
                                    ci_level=cfg.confidence_level)
        reference = mean_loss if cfg.reference_losses is None else float(_map_value(cfg.reference_losses, h))
        x2_mean = float(np.square(tail["underlying_return"]).mean()) if tail_ok else np.nan
        curve_reference = 0.5 * fit["gamma_down"] * reference ** 2
        curve_tail_mean = 0.5 * fit["gamma_down"] * x2_mean
        observed_max_loss = max(0.0, -float(valid["underlying_return"].min())) if n_valid else np.nan
        extrapolation = bool(reference > observed_max_loss) if np.isfinite([reference, observed_max_loss]).all() else False
        convexity_rows.append({"horizon": h, **fit, "reference_loss": reference, "reference_source": "observed_tail_mean" if cfg.reference_losses is None else "caller_reference",
                               "observed_max_loss": observed_max_loss, "reference_extrapolates": extrapolation,
                               "convexity_benefit_reference": curve_reference, "convexity_benefit_tail_mean": curve_tail_mean})
        if extrapolation:
            notes.append(f"h={h}: the convexity reference loss exceeds the observed maximum loss.")
        if fit["status"] != "ok":
            notes.append(f"h={h}: convexity {fit['status']}.")
        mb = rolling_max_drawdown(nav["underlying"], h, overlap=cfg.overlap)
        mp = rolling_max_drawdown(nav["strategy"], h, overlap=cfg.overlap)
        mdd = pd.DataFrame({"underlying_mdd": mb, "strategy_mdd": mp}).where(window["valid"], axis=0)
        drawdown_windows[h] = mdd
        mdd_ok = mdd.dropna()
        ced_b = empirical_expected_shortfall(mdd_ok["underlying_mdd"], cfg.ced_confidence)
        ced_p = empirical_expected_shortfall(mdd_ok["strategy_mdd"], cfg.ced_confidence)
        reduction = ced_b - ced_p
        thresholds = _tail_mask(window["underlying_return"], h, cfg)[1]
        rows.append({"horizon": h, "weight": float(weights[h]), "n_windows": n_valid, "n_tail_windows": n_tail, "n_tail_clusters": clusters,
                     "tail_threshold": thresholds, "mean_tail_loss": mean_loss, "ddc": ddc,
                     "tail_mean_hedge_return": benefit, "tail_median_hedge_return": float(tail["hedge_return"].median()) if tail_ok else np.nan,
                     "tail_positive_rate": float(tail["hedge_return"].gt(0).mean()) if tail_ok else np.nan,
                     "ddc_per_carry": _ratio(ddc, cost, cfg.cost_floor), "tail_to_carry": _ratio(benefit, cost, cfg.cost_floor),
                     "convexity_benefit_reference": curve_reference, "convexity_benefit_tail_mean": curve_tail_mean,
                     "convexity_to_carry": _ratio(curve_reference, cost, cfg.cost_floor),
                     "ced_underlying": ced_b, "ced_strategy": ced_p, "ced_reduction": reduction,
                     "ced_relative_reduction": reduction / ced_b if ced_b > 0 else np.nan,
                     "ced_reduction_to_carry": _ratio(reduction, cost, cfg.cost_floor),
                     "n_ced_windows": len(mdd_ok), "ced_tail_mass": len(mdd_ok) * (1 - cfg.ced_confidence),
                     "tail_status": tail_status})
        cost_rows.append({"horizon": h, **cost_protection_ratios(window["underlying_return"], window["strategy_return"])})
    horizon_table = pd.DataFrame(rows).set_index("horizon")
    convexity = pd.DataFrame(convexity_rows).set_index("horizon")
    cost_protection = pd.DataFrame(cost_rows).set_index("horizon")
    summary = aggregate_hedge_scores(horizon_table, cost, config=cfg)
    summary["normal_fraction"] = float(normal.sum() / valid_daily.sum()) if valid_daily.sum() else np.nan
    summary["normal_observations"] = int(normal.sum())
    summary["total_return_underlying"] = float(nav["underlying"].iloc[-1] - 1)
    summary["total_return_strategy"] = float(nav["strategy"].iloc[-1] - 1)
    summary["max_drawdown_underlying"] = float((1 - nav["underlying"] / nav["underlying"].cummax()).max())
    summary["max_drawdown_strategy"] = float((1 - nav["strategy"] / nav["strategy"].cummax()).max())
    if normal.sum() < 60:
        notes.append(f"Normal-day carry uses only {int(normal.sum())} daily returns.")
    if not valid_daily.all():
        audit["valid_daily_returns"] = int(valid_daily.sum())
    if audit["incomplete_nav_rows"]:
        notes.append("Windows containing missing NAVs are excluded. Two inputs missing the same date need an explicit sessions calendar to be detected.")
    if audit["median_calendar_days_between_rows"] > 3:
        notes.append("Input observations may be less frequent than daily. Check horizons and annualization.")
    if cfg.overlap:
        notes.append("Overlapping tail and CED windows are dependent. Counts are not independent event counts. HAC adjusts regression uncertainty only.")
    audit.update({"hedge_basis": cfg.hedge_basis, "normal_mask_source": normal_source,
                  "normal_daily_observations": int(normal.sum()), "tail_union_clusters": n_crisis_clusters,
                  "normalized_horizon_weights": weights.to_dict(), "short_horizons": short_group, "long_horizons": long_group,
                  "regression_return_basis": "total simple returns, cash adjustment not supplied",
                  "messages": notes, "config": asdict(cfg)})
    return HedgeEvaluation(summary, horizon_table, carry, convexity, cost_protection, daily, nav, tail_windows,
                           drawdown_windows, _episode_table(nav, cfg), audit, cfg)


def _comparison_grid(underlying_nav: pd.Series, strategies: Mapping[str, pd.Series], sessions: pd.DatetimeIndex | None) -> pd.DataFrame:
    if not strategies or not all(isinstance(name, str) and name for name in strategies):
        raise ValueError("strategies must be a nonempty mapping with nonempty string keys.")
    if "__underlying__" in strategies:
        raise ValueError("The name '__underlying__' is reserved.")
    validated = {"__underlying__": _validate_nav(underlying_nav, "__underlying__")}
    validated.update({name: _validate_nav(series, name) for name, series in strategies.items()})
    timezone = str(underlying_nav.index.tz)
    if any(str(s.index.tz) != timezone for s in validated.values()):
        raise ValueError("All series must have the same timezone.")
    start = max(s.index[0] for s in validated.values())
    end = min(s.index[-1] for s in validated.values())
    if start >= end:
        raise ValueError("Strategies do not share a usable common period.")
    frame = pd.concat(validated.values(), axis=1).loc[start:end]
    if sessions is not None:
        calendar = _validate_sessions(sessions, underlying_nav.index.tz)
        if not frame.index.isin(calendar).all():
            raise ValueError("Input observations lie outside sessions.")
        frame = frame.reindex(calendar[(calendar >= start) & (calendar <= end)])
    # Preserve the common grid. Never collapse a missing day into one return.
    return frame.where(frame.notna().all(axis=1), axis=0)


def compare_hedge_strategies(
    underlying_nav: pd.Series,
    strategies: Mapping[str, pd.Series],
    *,
    config: HedgeConfig | None = None,
    normal_mask: pd.Series | None = None,
    sessions: pd.DatetimeIndex | None = None,
    rank_by: str = "robust_tail_to_carry",
) -> tuple[pd.DataFrame, dict[str, HedgeEvaluation]]:
    """Evaluate multiple NAVs on the identical shared sample and rank them.

    The common span is the intersection of all date ranges. Missing rows are
    preserved on a shared calendar and excluded from every strategy together.
    All candidates therefore use identical benchmark tails and normal masks.
    Numerical scores are never changed by minimum-DDC constraints. Rank is
    withheld for a failed constraint or unavailable selected score. Carry
    budget is an informational flag, not an additional eligibility gate.
    ``rank_by='net_robust_protection'`` includes zero/negative-cost candidates.
    """
    cfg = config or HedgeConfig()
    _config_details(cfg)
    grid = _comparison_grid(underlying_nav, strategies, sessions)
    common_cfg = replace(cfg, alignment="common")
    results = {name: analyze_hedge_nav(grid["__underlying__"], grid[name], config=common_cfg,
                                      normal_mask=normal_mask, sessions=grid.index) for name in strategies}
    ranking = pd.DataFrame({name: result.summary for name, result in results.items()}).T
    ranking.index.name = "strategy"
    valid_scores = {"robust_tail_to_carry", "tail_to_carry", "ddc_per_carry", "ddc_per_1pct_cost", "convexity_to_carry", "convexity_tail_mean_to_carry", "ced_reduction_to_carry", "net_robust_protection"}
    if rank_by not in valid_scores:
        raise ValueError(f"rank_by must be one of {sorted(valid_scores)}.")
    values = pd.to_numeric(ranking[rank_by], errors="coerce")
    eligible = ranking["meets_minimum_ddc"].astype(bool) & np.isfinite(values)
    ranking["rank_eligible"] = eligible
    ranking["rank"] = values.where(eligible).rank(ascending=False, method="min").astype("Int64")
    ranking = ranking.sort_values(["rank", rank_by], ascending=[True, False], na_position="last")
    for result in results.values():
        result.diagnostics["comparison_common_sample"] = True
        result.diagnostics["comparison_candidate_count"] = len(strategies)
        result.diagnostics["calendar_supplied"] = sessions is not None
        result.diagnostics["comparison_grid_is_external_calendar"] = sessions is not None
    return ranking, results


def evaluate_ladder_variants(underlying_nav: pd.Series, variant_navs: Mapping[str, pd.Series], *, metric: str = "robust_tail_to_carry", quantile: float = 0.25, config: HedgeConfig | None = None, normal_mask: pd.Series | None = None, sessions: pd.DatetimeIndex | None = None) -> tuple[pd.Series, pd.DataFrame]:
    """Summarize separately backtested start-date / ladder variants.

    Date-shifting an existing NAV does not recreate a ladder. Supply actual
    alternative backtests. The quantile remains unavailable if any variant's
    metric is unavailable. All variants are compared on the same date span.
    """
    q = _finite_number(quantile, "quantile")
    if not 0 <= q <= 1:
        raise ValueError("quantile must be in [0, 1].")
    table, _ = compare_hedge_strategies(underlying_nav, variant_navs, config=config, normal_mask=normal_mask, sessions=sessions, rank_by=metric)
    values = pd.to_numeric(table[metric], errors="coerce")
    complete = bool(np.isfinite(values).all())
    summary = pd.Series({"metric": metric, "quantile": q, "n_variants": len(values), "n_valid_variants": int(np.isfinite(values).sum()),
                         "variant_score_quantile": float(values.quantile(q)) if complete else np.nan,
                         "mean": float(values.mean()) if complete else np.nan, "minimum": float(values.min()) if complete else np.nan,
                         "maximum": float(values.max()) if complete else np.nan,
                         "status": "ok" if complete else "incomplete_variant_scores"})
    return summary, table


def evaluate_tail_surface(
    underlying_nav: pd.Series,
    strategy_nav: pd.Series,
    *,
    loss_thresholds: Sequence[float] = (0.05, 0.10, 0.15, 0.20, 0.30),
    config: HedgeConfig | None = None,
    sessions: pd.DatetimeIndex | None = None,
) -> pd.DataFrame:
    """Conditional protection by historical loss threshold and horizon.

    Each cell uses observed intervals with R_B <= -loss_threshold. Mean loss
    is reported because actual severity differs across cells. This is an
    empirical conditional table, not a simulated equal-depth crash surface.
    Empty cells remain NaN with zero observations.
    """
    cfg = config or HedgeConfig()
    horizons, _, _, _ = _config_details(cfg)
    thresholds = tuple(_finite_number(x, "loss_threshold") for x in loss_thresholds)
    if not thresholds or len(set(thresholds)) != len(thresholds) or any(x <= 0 or x > 1 for x in thresholds):
        raise ValueError("loss_thresholds must be unique values in (0, 1].")
    normalized, _ = prepare_navs(underlying_nav, strategy_nav, alignment=cfg.alignment, sessions=sessions)
    rows = []
    for h in horizons:
        window = _horizon_returns(normalized, h, cfg.hedge_basis, cfg.overlap)
        for cutoff in thresholds:
            selected = window.loc[window.underlying_return <= -cutoff]
            n = len(selected)
            adequate = n >= cfg.min_tail_observations
            loss = -float(selected.underlying_return.mean()) if adequate else np.nan
            benefit = float(selected.hedge_return.mean()) if adequate else np.nan
            _, clusters = _interval_union(len(normalized), [selected])
            rows.append({"loss_threshold": cutoff, "horizon": h, "n_windows": n, "n_clusters": clusters,
                         "mean_observed_loss": loss, "mean_hedge_return": benefit,
                         "ddc": benefit / loss if adequate and loss > 0 else np.nan,
                         "positive_rate": float(selected.hedge_return.gt(0).mean()) if adequate else np.nan})
    return pd.DataFrame(rows).set_index(["loss_threshold", "horizon"]).sort_index()


def plot_hedge_diagnostics(result: HedgeEvaluation, *, figsize: tuple[float, float] = (12, 8)) -> Any:
    """Plot normalized NAVs, realized drawdowns, DDC and CED reductions."""
    import matplotlib.pyplot as plt
    fig, axes = plt.subplots(2, 2, figsize=figsize, constrained_layout=True)
    colors = ["#233B50", "#C27849"]
    result.nav.plot(ax=axes[0, 0], color=colors, lw=1.2)
    axes[0, 0].set_title("Normalized NAV")
    dd = result.nav / result.nav.cummax() - 1
    (100 * dd).plot(ax=axes[0, 1], color=colors, lw=1.1, legend=False)
    axes[0, 1].set_title("Drawdown from running peak (%)")
    h = result.horizons
    axes[1, 0].bar(h.index.astype(str), 100 * h["ddc"], color="#336B87")
    axes[1, 0].axhline(0, color="#818991", lw=0.7)
    axes[1, 0].set_title("Conditional drawdown coverage (%)")
    axes[1, 1].bar(h.index.astype(str), 100 * h["ced_reduction"], color="#557F97")
    axes[1, 1].axhline(0, color="#818991", lw=0.7)
    axes[1, 1].set_title("CED reduction (percentage points)")
    for ax in axes[1]:
        ax.set_xlabel("Horizon in trading observations")
    for ax in axes.ravel():
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", color="#E4E7EA", lw=0.5)
        ax.set_axisbelow(True)
    return fig


def plot_efficiency_comparison(ranking: pd.DataFrame, *, figsize: tuple[float, float] = (8, 5)) -> Any:
    """Plot annual cost against robust protection for a comparison table."""
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=figsize, constrained_layout=True)
    for name, row in ranking.iterrows():
        x, y = float(row["annual_cost"]), float(row["robust_benefit"])
        if np.isfinite([x, y]).all():
            ax.scatter(100 * x, 100 * y, s=70, color="#336B87" if row["rank_eligible"] else "#ADB3BA")
            ax.annotate(name, (100 * x, 100 * y), xytext=(6, 6), textcoords="offset points")
    ax.axhline(0, color="#999999", lw=0.7)
    ax.axvline(0, color="#999999", lw=0.7)
    ax.set_xlabel("Annual hedge cost (% per year)")
    ax.set_ylabel("Robust conditional protection (%)")
    ax.set_title("Hedge protection and annual cost")
    ax.spines[["top", "right"]].set_visible(False)
    return fig


__all__ = ["HedgeConfig", "HedgeEvaluation", "prepare_navs", "analyze_hedge_nav", "compare_hedge_strategies",
           "aggregate_hedge_scores", "estimate_carry", "rolling_max_drawdown", "conditional_expected_drawdown",
           "empirical_expected_shortfall", "fit_downside_convexity", "cost_protection_ratios",
           "evaluate_drawdown_episodes", "evaluate_ladder_variants", "evaluate_tail_surface", "plot_hedge_diagnostics", "plot_efficiency_comparison"]


# Reproducible synthetic NAVs used by the example notebook.
import numpy as np
import pandas as pd



_ANNUALIZATION = 252
_INITIAL_NAV = 100.0
_COST_PER_TURNOVER = 0.0005
_MAX_SHORT_WEIGHT = 0.9


def _lagged_hedge_returns(
    underlying: pd.Series,
    underlying_returns: pd.Series,
    *,
    peak_window: int,
    trend_span: int,
    drawdown_scale: float,
    trend_scale: float,
    adjustment_span: int,
) -> tuple[pd.Series, pd.Series]:
    """当日終値で求めた目標比率を翌営業日から適用し、初日は保有ゼロとする。"""
    recent_peak = underlying.rolling(peak_window, min_periods=1).max()
    drawdown = (1.0 - underlying / recent_peak).clip(lower=0.0)
    trend_level = underlying.ewm(span=trend_span, adjust=False).mean()
    below_trend = (1.0 - underlying / trend_level).clip(lower=0.0)

    severity = (
        0.65 * drawdown / drawdown_scale
        + 0.35 * below_trend / trend_scale
    ).clip(lower=0.0, upper=1.0)
    target_weight = (
        (_MAX_SHORT_WEIGHT * severity)
        .ewm(span=adjustment_span, adjust=False)
        .mean()
        .clip(lower=0.0, upper=_MAX_SHORT_WEIGHT)
    )

    # t 日の損益に使う比率は、t-1 日の終値までで決定済み。
    held_weight = target_weight.shift(1, fill_value=0.0)
    previous_weight = held_weight.shift(1, fill_value=0.0)
    turnover = (held_weight - previous_weight).abs()
    hedged_returns = (
        (1.0 - held_weight) * underlying_returns
        - _COST_PER_TURNOVER * turnover
    )
    return hedged_returns, held_weight


def make_demo_navs(
    seed: int = 7,
    n_days: int = 3500,
) -> tuple[pd.Series, dict[str, pd.Series]]:
    """原資産 NAV と 3 種類のヘッジ後 NAV を生成する。

    Parameters
    ----------
    seed : int, default 7
        NumPy の乱数シード。同じ引数で同じ結果を返す。
    n_days : int, default 3500
        日次リターンの本数。300 以上の整数を指定する。返す各 Series は
        初期時点 t0 を含むため長さが n_days + 1 になる。

    Returns
    -------
    underlying : pandas.Series
        name='underlying'、初期値 100 の正の NAV。2010-01-04 を t0 とする
        月曜から金曜の DatetimeIndex を持つ。attrs['event_windows'] には
        シナリオ名、開始日、終了日、営業日数、原資産の期間リターンを記録する。
    hedged : dict[str, pandas.Series]
        'fast'、'balanced'、'slow' の NAV。それぞれ原資産と同じ日付、
        同じ初期値を持つ。これらは前日までのトレンド／ドローダウンに基づく
        動的ショートの説明用サンプルであり、プット・デルタの複製ではない。

    Notes
    -----
    年率換算は 252 営業日、現金金利はゼロ。ヘッジ比率 h は 0 から 0.9。
    t 日のリターンは次式で計算し、当日の価格を当日のヘッジ判断に使わない。

        r_P[t] = (1 - h[t-1]) * r_B[t]
                 - 0.0005 * abs(h[t-1] - h[t-2])

    初期比率はゼロ。5 bps の売買コストをヘッジ比率の変化に課す。ショート
    比率はヘッジ後ポートフォリオの期首 NAV に対する想定元本比率に相当する。
    対象期間の末尾ではヘッジを強制解消しない。シナリオの配置は n_days に
    応じて変わるため、期間を延長した出力は短い出力の単純な続きにはならない。
    """
    if isinstance(n_days, (bool, np.bool_)) or not isinstance(
        n_days, (int, np.integer)
    ):
        raise TypeError("n_days は 300 以上の整数を指定してください。")
    if n_days < 300:
        raise ValueError("n_days は 300 以上を指定してください。")
    if isinstance(seed, (bool, np.bool_)) or not isinstance(
        seed, (int, np.integer)
    ):
        raise TypeError("seed は 0 以上の整数を指定してください。")
    if seed < 0:
        raise ValueError("seed は 0 以上を指定してください。")

    n_days = int(n_days)
    rng = np.random.default_rng(int(seed))
    dates = pd.bdate_range("2010-01-04", periods=n_days + 1, name="date")

    # 通常期間の対数収益率。年率 8% は対数収益率のドリフトを表す。
    log_returns = (
        0.08 / _ANNUALIZATION
        + 0.145 / np.sqrt(_ANNUALIZATION) * rng.standard_normal(n_days)
    )
    event_windows: list[dict[str, object]] = []

    def write_event(
        start: int,
        name: str,
        kind: str,
        length: int,
        total_return: float,
        noise_scale: float,
        shape: np.ndarray | None = None,
    ) -> int:
        """期間累積収益率を固定し、日々の変動を加えたシナリオを配置する。"""
        noise = noise_scale * rng.standard_normal(length)
        increments = noise - noise.mean()
        if shape is not None:
            increments += shape - shape.mean()
        increments += np.log1p(total_return) / length
        log_returns[start : start + length] = increments
        event_windows.append(
            {
                "name": name,
                "kind": kind,
                "start": dates[start + 1].strftime("%Y-%m-%d"),
                "end": dates[start + length].strftime("%Y-%m-%d"),
                "n_days": length,
                "underlying_return": float(total_return),
            }
        )
        return start + length

    # 必須シナリオは計 280 日。最初に 20 日以上の通常期間を置き、残りの
    # 通常期間はイベント群の前後へ配分する。最短 300 日でも重複しない。
    extra_gap, remainder = divmod(n_days - 300, 6)
    gaps = np.full(6, extra_gap, dtype=int)
    gaps[:remainder] += 1
    gaps[0] += 20
    cursor = int(gaps[0])

    first_shock = np.log1p(np.array([-0.085, -0.060, 0.016]))
    cursor = write_event(
        cursor, "短期急落 A", "short_shock", 3,
        float(np.expm1(first_shock.sum())), 0.0015, first_shock,
    )
    cursor = write_event(
        cursor, "急落 A 後の反発", "rebound", 12, 0.14, 0.006,
        np.linspace(0.004, -0.004, 12),
    )
    cursor += int(gaps[1])

    cursor = write_event(
        cursor, "63 営業日の下落", "slow_bear", 63, -0.22, 0.007,
        np.linspace(0.001, -0.001, 63),
    )
    cursor = write_event(
        cursor, "63 日下落後の反発", "rebound", 14, 0.18, 0.007,
        np.linspace(0.004, -0.004, 14),
    )
    cursor += int(gaps[2])

    second_shock = np.log1p(np.array([-0.110, 0.025, -0.055]))
    cursor = write_event(
        cursor, "短期急落 B", "short_shock", 3,
        float(np.expm1(second_shock.sum())), 0.0015, second_shock,
    )
    cursor = write_event(
        cursor, "急落 B 後の反発", "rebound", 10, 0.16, 0.007,
        np.linspace(0.005, -0.005, 10),
    )
    cursor += int(gaps[3])

    cursor = write_event(
        cursor, "126 営業日の下落", "slow_bear", 126, -0.30, 0.006,
        np.linspace(0.0008, -0.0008, 126),
    )
    cursor = write_event(
        cursor, "126 日下落後の反発", "rebound", 21, 0.30, 0.007,
        np.linspace(0.004, -0.004, 21),
    )
    cursor += int(gaps[4])

    whipsaw_shape = np.tile(np.repeat([-0.011, 0.011], 7), 2)
    cursor = write_event(
        cursor, "往復相場", "whipsaw", 28, 0.0, 0.003, whipsaw_shape,
    )
    cursor += int(gaps[5])
    if cursor != n_days:
        raise RuntimeError("サンプルのシナリオ配置が指定営業日数と一致しません。")

    # 指数化して r > -1 を満たす。極端な乱数にも有限の正の NAV を保つ。
    log_returns = np.clip(log_returns, -0.30, 0.30)
    underlying_returns = pd.Series(
        np.concatenate(([0.0], np.expm1(log_returns))), index=dates,
    )
    underlying = (
        _INITIAL_NAV * (1.0 + underlying_returns).cumprod()
    ).rename("underlying")

    for event in event_windows:
        start_pos = int(dates.get_loc(event["start"]))
        end_pos = int(dates.get_loc(event["end"]))
        event["underlying_return"] = float(
            underlying.iloc[end_pos] / underlying.iloc[start_pos - 1] - 1.0
        )

    configurations = {
        "fast": {
            "peak_window": 21,
            "trend_span": 10,
            "drawdown_scale": 0.055,
            "trend_scale": 0.020,
            "adjustment_span": 2,
        },
        "balanced": {
            "peak_window": 63,
            "trend_span": 42,
            "drawdown_scale": 0.130,
            "trend_scale": 0.045,
            "adjustment_span": 7,
        },
        "slow": {
            "peak_window": 126,
            "trend_span": 126,
            "drawdown_scale": 0.250,
            "trend_scale": 0.080,
            "adjustment_span": 21,
        },
    }
    hedged: dict[str, pd.Series] = {}
    for name, parameters in configurations.items():
        returns, held_weight = _lagged_hedge_returns(
            underlying, underlying_returns, **parameters
        )
        nav = (_INITIAL_NAV * (1.0 + returns).cumprod()).rename(name)
        nav.attrs = {
            "demo_only": True,
            "annualization": _ANNUALIZATION,
            "cash_rate": 0.0,
            "cost_per_unit_turnover": _COST_PER_TURNOVER,
            "max_short_weight": _MAX_SHORT_WEIGHT,
            "mean_short_weight": float(held_weight.iloc[1:].mean()),
            "parameters": parameters.copy(),
        }
        hedged[name] = nav

    underlying.attrs = {
        "demo_only": True,
        "seed": int(seed),
        "n_return_days": n_days,
        "annualization": _ANNUALIZATION,
        "cash_rate": 0.0,
        "event_windows": event_windows,
    }
    return underlying, hedged

__all__.append("make_demo_navs")
