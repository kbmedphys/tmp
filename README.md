

import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, ListedColormap
from cycler import cycler

# ==================================================
# Primary & Supporting Colors
# ==================================================

PRIMARY = [
    "#233B50",  # Navy
    "#C27849",  # Copper
    "#336B87",  # Steel Blue
    "#8BAEC2",  # Light Blue
    "#D63232",  # Gundam Red
]

SUPPORT = {
    "zero":      "#818991",
    "grid":      "#E4E7EA",
    "inactive":  "#ADB3BA",
    "reference": "#999999",
}

# ==================================================
# Colormap Definitions
# ==================================================

COLOR_MAPS = {
    "Multi-hue": [
        "#233B50", "#336B87", "#8BAEC2",
        "#ADB3BA", "#E4E7EA", "#C27849",
        "#D63232",
    ],
    "Blue-Red": [
        "#233B50", "#336B87", "#8BAEC2",
        "#FFFFFF",
        "#F2B9B9", "#D63232", "#A82020",
    ],
    "Blue-Copper": [
        "#233B50", "#336B87", "#8BAEC2",
        "#FFFFFF",
        "#E9CDB9", "#C27849", "#98522E",
    ],
    "Sequential-Blue": [
        "#FFFFFF", "#E4E7EA", "#C7DCE7",
        "#8BAEC2", "#557F97", "#336B87",
        "#233B50",
    ],
    "Sequential-Red": [
        "#FFFFFF", "#F9E5E5", "#F2B9B9",
        "#E98B8B", "#E05C5C", "#D63232",
        "#A82020",
    ],
    "Sequential-Copper": [
        "#FFFFFF", "#F3E6DC", "#E9CDB9",
        "#DDA784", "#C27849", "#AD6236",
        "#854827",
    ],
    "Sequential-Gray": [
        "#FFFFFF", "#E4E7EA", "#CFD3D8",
        "#ADB3BA", "#999999", "#818991",
        "#535D67",
    ],
}

CMAPS = {
    name: LinearSegmentedColormap.from_list(
        name, colors, N=256
    )
    for name, colors in COLOR_MAPS.items()
}

CMAPS["Qualitative"] = ListedColormap(
    PRIMARY, name="Qualitative"
)

# ==================================================
# Matplotlib Default Color Cycle
# ==================================================

plt.rcParams["axes.prop_cycle"] = cycler(color=PRIMARY)
