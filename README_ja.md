# NAVによるヘッジ戦略評価

原資産のNAVと、原資産にヘッジを加えた戦略のNAVを、2本の `pd.Series` として渡して評価します。5つの主要指標、コスト控除後の保護、期間別の診断表、下落イベント別評価、複数戦略の比較を実装しています。

実データは含まれていません。Notebookの初期状態は、計算の動作を確認するための架空データです。実際の満期・ストライク・ラダーの優劣は、各仕様で別々に計算したNAVを入力して評価してください。

## ファイルと実行環境

| ファイル | 用途 |
| --- | --- |
| `Hedge_NAV_Analysis.ipynb` | 全関数を含む単独完結Notebook。外部のPythonモジュールを読み込まず実行できます |
| `hedge_nav_metrics.py` | 既存Notebookやプログラムからimportする単独完結モジュール |
| `test_hedge_nav_metrics.py` | 手計算、数学的恒等式、欠損、共通期間、回帰推定の検証 |
| `README_ja.md` | 計算仕様と利用方法 |

Python 3.10以降を想定しています。計算の依存ライブラリはNumPyとpandasです。グラフ描画にはMatplotlib、Notebookの表示にはIPythonを使います。推定ではstatsmodelsを必要としません。実行中にデータ取得やパッケージのインストールは行いません。

## 最小の利用例

```python
from hedge_nav_metrics import analyze_hedge_nav

# underlying_nav と strategy_nav は、DatetimeIndexを持つ正のNAVのSeries
result = analyze_hedge_nav(underlying_nav, strategy_nav)

display(result.summary.to_frame("value"))
display(result.horizons)
display(result.carry)
display(result.convexity)
```

NAVは同じ通貨・分配金処理・入出金調整・評価時刻にそろえてください。売買費用やファンディングが戦略NAVに含まれていれば、そのまま評価に反映されます。評価関数は追加費用を重ねて控除しません。

データ読み込みの一例です。

```python
import pandas as pd

data = pd.read_csv("navs.csv", parse_dates=["Date"]).set_index("Date")
underlying_nav = data["Underlying_NAV"]
strategy_nav = data["Hedged_NAV"]
```

元データは関数内で書き換えません。指数水準が100、10,000などと異なっていても、それぞれ評価開始日を1に正規化します。

## 初期設定

| 項目 | `HedgeConfig()` の初期値 |
| --- | --- |
| 評価期間 | 1、5、21、63、126観測 |
| 通常の集約ウェイト | 全期間を等ウェイト |
| 短期群 | 1、5観測 |
| 長期群 | 63、126観測 |
| 頑健性評価の短期ウェイト | 25〜75% |
| 下落判定 | 各期間の原資産リターンが、その標準偏差のマイナス1倍を下回る |
| キャリー | 全下落窓の内部を含む日次区間を除いた、平常時の日次差分の年率換算 |
| 年率換算 | 252観測 |
| CED | 窓内最大DDの悪い側5%の平均 |
| 最低DDC制約 | 未設定 |
| キャリー予算 | 未設定 |
| 比率の分母下限 | 年率 `1e-8`。数値的なゼロ判定 |
| Netのコスト年数 | 下落イベント外の平常時2年分 |
| NAVの日付 | 完全一致を要求 |

期間は暦日数ではありません。NAVの取引日カレンダーにおける観測数です。週次・月次など日次より低い頻度のデータを使う場合は、期間と年率換算を変更してください。同じ日付に複数観測がある日中データには対応していません。

21観測を集約スコアの分子から外し、主要4期間を等ウェイトにする例です。平常時の判定には、ウェイトがゼロの21観測の下落窓も含みます。

```python
from hedge_nav_metrics import HedgeConfig, analyze_hedge_nav

config = HedgeConfig(
    horizons=(1, 5, 21, 63, 126),
    horizon_weights={1: 0.25, 5: 0.25, 21: 0.0, 63: 0.25, 126: 0.25},
    short_horizons=(1, 5),
    long_horizons=(63, 126),
    short_weight_bounds=(0.25, 0.75),
    tail_method="sigma",
    tail_sigma=1.0,
    carry_method="normal",
    annualization=252,
    ced_confidence=0.95,
    min_ddc=0.10,
    carry_budget=0.02,
    cost_floor=0.0005,       # 年率5bp。ここでは利用例として指定
    normal_wait_years=2.0,
)
result = analyze_hedge_nav(underlying_nav, strategy_nav, config=config)
```

最低DDCや5bpのコスト下限は経済的に普遍の基準ではありません。制約は任意設定です。設定した最低DDCに未達でも数値は計算して表示し、順位の対象から外します。キャリー予算の判定は情報表示だけに使い、順位への追加制約にはしません。

正のウェイトを持つ期間の値が不足していれば、その値を必要とする集約指標を `NaN` にします。残りの期間へ自動的に再配分しません。頑健性指標は短期群・長期群を使用し、通常の加重平均指標は `horizon_weights` 全体を使用します。

## NAVからのヘッジ効果の定義

原資産NAVを \(U_t\)、戦略NAVを \(P_t\) とします。初期設定の `hedge_basis="return_difference"` は次の区間リターン差です。

\[
x_{t,h}=U_t/U_{t-h}-1,
\qquad y_{t,h}=P_t/P_{t-h}-U_t/U_{t-h}.
\]

日次差分を \(a_t=r^P_t-r^U_t\) とすると、\(\prod(1+a_t)-1\) はこの区間リターン差に一致しません。複数日の分析はNAVの両端から直接計算します。

例えば \(U=(100,110,99)\)、\(P=(100,105,99.75)\) では、日次差は−5%、+5%です。日次差の複利は−0.25%ですが、正しい2期間の差は+0.75%です。

2本のNAVだけで識別できるのは戦略全体と原資産の差です。ヘッジの独立口座の収益率、先物枚数、証拠金、デルタ、売買費用の個別寄与は識別できません。ヘッジ以外にも資産配分や費用が異なる場合、それらの影響も含まれます。

### 共通元本の差額を使う場合

`hedge_basis="wealth_difference"` を指定すると、\(u_t=U_t/U_0\)、\(p_t=P_t/P_0\) を使い、

\[
y^{W}_{t,h}=
\frac{(p_t-p_{t-h})-(u_t-u_{t-h})}{u_{t-h}}
\]

を計算します。共通評価初日の投資額と現物保有数量が一致し、その現物部分を維持しているという解釈を置ける場合に使います。評価期間を切り替えて再正規化すると、この前提を置く開始日も変わります。初期設定のリターン差と、この共通元本の差額は意味が異なります。

## 主要5指標とコスト控除後の保護

下落イベント集合を \(T_h\)、平均原資産損失を \(d_h=-E[x_h\mid T_h]\)、平均ヘッジ効果を \(B_h=E[y_h\mid T_h]\)、年率コストを \(C\) とします。

\[
DDC_h=-\frac{\sum_{t\in T_h}y_{t,h}}{\sum_{t\in T_h}x_{t,h}},
\qquad d_hDDC_h=B_h.
\]

DDCは個々の保護率の単純平均を使いません。出力のリターン・コスト・DDCはすべて小数です。たとえばDDCの0.30は原資産損失の30%をカバーしたことを示します。

| `summary` のキー | 計算式 | 読み方 |
| --- | --- | --- |
| `ddc_per_carry` | \(\sum_hw_hDDC_h/C\) | 損失カバー率を年率コストで調整 |
| `ddc_per_1pct_cost` | 上記の0.01倍 | 年率コスト1%当たりのDDC |
| `tail_to_carry` | \(\sum_hw_hB_h/C\) | 加重した条件付き保護額が賄える平常時コスト年数 |
| `robust_tail_to_carry` | \(\min_{v\in[a,b]}[vB_S+(1-v)B_L]/C\) | 短期ウェイトの範囲内で最も低い効率 |
| `convexity_to_carry` | \(\sum_hw_h\frac12\gamma^-_h \ell_h^2/C\) | 評価下落幅で測った回帰曲率の寄与／コスト。初期設定では \(\ell_h=d_h\) |
| `ced_reduction_to_carry` | \(\sum_hw_h(CED_h(U)-CED_h(P))/C\) | 窓内最大DDの悪い側平均の改善幅／コスト |
| `net_robust_protection` | \(B_{robust}-\tau C\) | 下落イベント外の平常時コストを単利で控除した保護額 |

\(B_S,B_L\) は各群内のウェイトを正規化した平均保護額です。目的関数がウェイトに対して線形なので、最悪値はウェイト範囲の端点だけから求められます。25〜75%では、

\[
B_{robust}=\tfrac12(B_S+B_L)-\tfrac14|B_S-B_L|.
\]

これらの複数期間の統合は、今回の分析用の設計です。期間ウェイトは評価上の選好を表し、下落の年間発生頻度を意味しません。1つの危機が複数の期間別集計に入る場合があります。

### 回帰曲率

回帰式は、

\[
y=\alpha+\beta x+
\tfrac12\gamma_-x^2I(x<0)+
\tfrac12\gamma_+x^2I(x\ge0)+\varepsilon
\]

です。係数と標準誤差・信頼区間を `result.convexity` に返します。HACにはBartlett重みと \(n/(n-4)\) の有限標本補正を使います。初期設定のラグ数は、ローリング分析では \(\max(h-1,\lfloor4(n/100)^{2/9}\rfloor)\)、非重複分析では後者です。観測数未満に切り詰め、実際のラグ数を表示します。欠損ペア除外後の有効観測をラグの単位とします。

信頼区間は正規近似です。HACは回帰の不確実性に対する調整であり、TCRやランキングの信頼区間を計算するものではありません。回帰は原資産のトータルリターンを使い、無リスク金利の控除は行っていません。

`convexity_benefit_reference` は \(\frac12\gamma_-\ell_h^2\) で、初期設定では \(\ell_h=d_h\)、`reference_losses` を指定した場合はその値です。`convexity_benefit_tail_mean` は \(\frac12\gamma_-E[x_h^2\mid T_h]\) です。平均下落幅の二乗と下落幅の二乗平均は異なるため、両方を返します。集約した後者は `convexity_tail_mean_to_carry` です。

`reference_losses=0.10` を指定すれば、回帰式の曲率寄与を−10%で評価できます。この設定はDDCや実測TCRを変更しません。観測された最大下落を超える評価点では `reference_extrapolates=True` にします。実際の同じ深さ・異なる速度の経路を再現するには、売買モデルによる別のシミュレーションが必要です。

回帰上の曲率にはNAVの分母や複利・経路の影響が入ります。オプションの瞬間的なGammaとは意味が異なります。推定に必要な標本やランクが足りない場合、係数をゼロに置かず、`NaN` と `status` を返します。

### CED

各h期間の窓にh+1個のNAVを入れ、その窓の最初にピークをリセットして最大DDを計算します。原資産と戦略の共通の有効窓を用い、それぞれの最大DD分布の上側ESを取ります。

ESは悪い側の標本数が整数にならない場合、境界観測の重みを按分します。単に分位点以上の損失の平均を取る方法による、同値や標本数の偏りを避けています。`ced_tail_mass` は尾部が何観測分に相当するかを示します。

ここで使うのは割合で測った最大DDです。加法的累積損益に対して導出されたCEDの凸性・正の同次性を、この割合版の性質としては仮定していません。

## キャリーの定義とゼロ近傍

日次差分を \(a_t\) とすると、初期設定は

\[
C=-252E[a_t\mid t\in Normal].
\]

これは平常時の日次平均から求める条件付きの年率コストです。実際の1年間に支払った総費用とは異なり、平常時の割合は掛けません。下落日を取り除くと、平常時に残る上昇の影響が大きくなり、上昇を取り逃すコストが大きな年率値になる場合があります。

| `carry_method` | 意味 |
| --- | --- |
| `normal` | 指定した平常時に限った年率コスト |
| `full` | 全期間の日次差分から求める年率コスト |
| `up` | 原資産の日次リターンが正の日に限った年率コスト |
| `beta_adjusted_normal` | 全期間の線形βを控除した日次差分の平常時コスト |

4種類を常に `result.carry` に表示します。β調整後キャリーは診断用として有用ですが、線形βの保護を含む分子と組み合わせると解釈が変わります。主指標の初期設定は `normal` です。

`normal_mask` がない場合、設定したすべての期間の下落窓の内部を含む日次区間を除外します。ウェイトが0の期間も、この平常時の定義には含まれます。閾値や評価期間によって平常時コストは変化するので、`normal_observations` と `normal_fraction` を確認してください。下落窓の標準偏差や平常時の区分は全標本を使う事後的評価です。

運用上のキャリー計測期間が決まっている場合は、既存定義のマスクを渡せます。Trueの日を平常時として使用します。

```python
normal_mask = pd.Series(True, index=underlying_nav.index)
normal_mask.loc["2020-02-19":"2020-04-30"] = False
normal_mask.loc["2022-01-01":"2022-12-31"] = False

result = analyze_hedge_nav(
    underlying_nav, strategy_nav,
    config=config,
    normal_mask=normal_mask,
)
```

日付は指定例です。実際に使う危機期間は分析対象と測定方針に合わせて設定してください。

`annual_cost` は正値が費用、負値がプラスのキャリーです。ゼロ近傍や負のコストでは、キャリーを分母とする5指標を `NaN` にします。絶対値への変換や小さい正数への置換は行いません。`net_robust_protection` は、コストがゼロ・負でも計算できます。

## 複数戦略の比較

```python
from hedge_nav_metrics import compare_hedge_strategies

strategies = {
    "1M_ATM_1ladder": nav_a,
    "3M_95pct_3ladders": nav_b,
    "6M_90pct_6ladders": nav_c,
}

ranking, details = compare_hedge_strategies(
    underlying_nav,
    strategies,
    config=config,
    rank_by="robust_tail_to_carry",
)

display(ranking[[
    "rank", "robust_tail_to_carry", "annual_cost", "short_ddc", "long_ddc",
    "ddc_profile", "cost_within_budget", "meets_minimum_ddc",
]])
```

全候補の共通評価期間・日付グリッド・有効窓にそろえて計算します。欠損を飛ばして複数日の変化を1日扱いする処理は行いません。異なる開始日のNAVを比較すると、単独評価時とは評価開始日や結果が変わります。

比率が計算できない候補も比較表に残します。コストがゼロやマイナスの候補を含める場合は、全候補を `rank_by="net_robust_protection"` で比較できます。`eligible` は頑健性TCRを用いる際の判定、`rank_eligible` は指定した指標で実際に順位が付くかどうかです。

得意な期間を示す `ddc_profile` は短期・長期の群平均DDCの大小から判定します。下落幅が異なるため、保護額の大小と一致するとは限りません。

## 下落速度・下落深度・ラダー開始日の分析

ローリング63観測の中に1日急落が入る場合があります。`horizon=63` だけで緩やかな下落への強さを判定することはできません。

`result.episodes` は原資産の実際のピークから谷、回復までを追跡します。`decline_sessions` がピークから谷までの長さ、`depth` が下落幅です。閾値は `episode_min_depth`、速度分類は `episode_short_max` と `episode_long_min` で変更できます。回復前の最新イベントは残し、回復日や回復時点の指標を欠損にします。

`giveback_to_recovery` は同じピークを起点にしたヘッジ効果の谷から回復までの減少です。実際のヘッジ口座の実現利益額とは異なる場合があります。

下落深度と期間の表は次のように作れます。

```python
from hedge_nav_metrics import evaluate_tail_surface

surface = evaluate_tail_surface(underlying_nav, strategy_nav, config=config)
display(surface["ddc"].unstack("horizon"))
display(surface["n_windows"].unstack("horizon"))
```

各セルは「該当期間に閾値以上に下落した実測窓」の平均です。同じ−10%閾値でも平均下落幅は期間によって異なるため、`mean_observed_loss` を併記します。未観測セルは補間しません。

ラダー開始日の頑健性は、開始日を変えて実際に再計算した複数のNAVで測定します。

```python
from hedge_nav_metrics import evaluate_ladder_variants

ladder_summary, ladder_table = evaluate_ladder_variants(
    underlying_nav,
    {"start_A": nav_start_a, "start_B": nav_start_b, "start_C": nav_start_c},
    config=config,
    metric="robust_tail_to_carry",
    quantile=0.25,
)
```

単一の戦略NAVを日付シフトする処理では、異なるラダー開始日のバックテストを再現できません。1候補でもスコアが不足する場合、下位25%分位を勝手に残りの候補から算出せず、`incomplete_variant_scores` を返します。

## 欠損と取引日カレンダー

初期設定は日付の完全一致、正かつ有限のNAVを要求します。日時重複、逆順、0以下のNAV、無限値は入力エラーにします。

```python
config_common = HedgeConfig(alignment="common")
result = analyze_hedge_nav(
    underlying_nav, strategy_nav,
    config=config_common,
    sessions=trading_sessions,   # 任意の公式取引日カレンダー
)
```

`alignment="common"` では共通の期間へ切り詰め、観測日の和集合上で欠損を保持します。欠損を含むリターン・最大DDの窓は無効になります。両方のNAVから同じ日が欠けている場合は、`sessions` がなければ休場日との区別ができません。国別休日の自動挿入や補完は行いません。

重複するローリング窓は独立な危機回数ではありません。`n_tail_windows` と連結した区間数 `n_tail_clusters` を返します。後者も統計的独立性を保証する数ではありません。`overlap=False` では評価開始日に固定した非重複窓を使います。端の端数期間は含めません。

## 追加の費用対保護比率

`result.cost_protection` は同一期間の原資産リターン \(B\) と戦略リターン \(S\) から、S&P DJIの4成分とその純額比率、MillimanのHCPを計算します。

\[
CPR=\frac{E[B^+-S^+]}{E[B^--S^-]},
\qquad HCP=\frac{E[(B-S)^+]}{E[(S-B)^+]}.
\]

ここで \(x^+=\max(x,0)\)、\(x^-=\max(-x,0)\) です。CPRは分母が負でも算術的な値を残し、`nonpositive_net_protection` を明示します。分母がゼロなら未定義です。この補助表は主要ランキングには使用しません。

HCPは小さいほど費用効率が高い定義です。上昇局面の超過収益も含むため、テールだけの指標ではありません。利益がなく損失だけなら正の無限大、差分がすべてゼロなら `NaN` を返します。

## 出力一覧

| 属性 | 内容 |
| --- | --- |
| `summary` | 集約指標、短期・長期の平均、キャリーと適格性 |
| `horizons` | 期間別DDC、条件付き損益、正のヒット率、CED、観測数 |
| `carry` | 4種類のキャリー、標本数、日次β |
| `convexity` | 回帰係数、HAC標準誤差・信頼区間、評価点、識別状態 |
| `cost_protection` | S&P／Millimanの補助指標 |
| `daily` | 日次リターン差、共通元本の差額、平常・危機マスク |
| `nav` | 正規化した共通日付上のNAV |
| `tail_windows[h]` | 採用された全イベント窓の開始日・終了日・損益 |
| `drawdown_windows[h]` | 各窓の原資産・戦略の最大DD |
| `episodes` | 原資産の非重複ピーク・谷・回復のイベント |
| `diagnostics` | 有効期間、欠損、ウェイト、標本数に関する注記、全設定 |

`plot_hedge_diagnostics(result)` はNAV、DD、DDC、CED改善幅の4図を返します。`plot_efficiency_comparison(ranking)` は年率費用と頑健性を考慮した保護額の比較図です。

## 検証

```bash
python -m unittest -v test_hedge_nav_metrics
```

検証にはDDCの合計比率、正確な複数日差分、NAVの定数倍不変性、原資産と同一NAV、固定ショート相当、窓内ピークのリセット、分数重みのES、既知係数の回復、独立に計算したHAC共分散、キャリーの符号、欠損・共通期間を含みます。

## 方法論の出典

期間統合と頑健性ペナルティは今回の評価設計です。以下の資料を方法論の参考にしました。

- [Morgan Stanley, A New Paradigm for Risk Mitigation Portfolio Overlays, 2026, Exhibit 3](https://macrominds.org/wp-content/uploads/Macro_Minds_Conference_A_New_Paradigm_for_Risk_Mitigation_Portfolio_Overlays_20260529.pdf#page=3) にあるDDCの定義。
- [Bourgois and Tom, Tails, You Lose, Journal of Indexes, 2014](https://www.etf.com/docs/magazine/2/2014_243.pdf#page=35) のTail-to-Carry Ratio。
- [Jabłecki, Perspectives on Tail Risk Hedging, 2026](https://qfrg.wne.uw.edu.pl/wp-content/uploads/2026/02/qfrg_trh.pdf#page=14) の条件付きヘッジ損益／コスト。
- [PIMCO, A Theoretical Framework for Equity-Defensive Strategies, 2019, Equation 1](https://www.pimco.com/us/en/documents/ec069a01c89f024f95cb3ffd09df2e8abf2bf7833bd7590cfd5f00a55912b90e6a12db31fa6e35d1b9e0449f2c02e193?app=dot) の上昇側・下落側の二次回帰。
- [Goldberg and Mahmoud, Drawdown From Practice to Theory and Back Again, 2017](https://edoc.unibas.ch/entities/publication/dccfc907-d487-4f9a-a1a6-243192eb9d5b) の最大DD分布の尾部平均。
- [S&P DJI et al., Beyond Volatility, 2023](https://www.spglobal.com/spdji/en/documents/research/research-beyond-volatility-a-new-way-to-look-at-risk-managed-index-strategy-performance.pdf#page=28) のCost/Protection Ratio。
- [Graves and Mo, Managed Risk Investment Solutions, Milliman, 2025](https://www.milliman.com/en/insight/managed-risk-investment-solutions-case-study-fund-performance) のHCP。
