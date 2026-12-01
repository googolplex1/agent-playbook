---
name: python-plotting
description: Use when creating, styling, or reviewing Python plots, especially HoloViews figures from pandas DataFrames. Give curves, scatter plots, bars, and heatmaps a consistent look across notebooks and reports.
---

# Plot with HoloViews

Use the project's plotting helpers and style if it has them. Otherwise, start with HoloViews and the Bokeh backend. [Preview the default style](assets/preview.png).

## Set the style once

Use [plot_style.py](assets/plot_style.py) as the starting point for the project's plotting module. Import it from the project, not from an agent installation path. For a one-file deliverable, include the relevant settings in that file. Call `configure_bokeh_plots()` once in the notebook or application that owns the session. A library helper should return a HoloViews object and leave display, export, and global settings to its caller.

The preset uses a white background, a light grid, and the same type sizes across figures. Give each named series a stable color: filtering out one device must not change another device's color. Assign colors by name when comparing plots; use a different dash or marker as well when the distinction matters. Use a sequential color scale for magnitudes. Use a diverging scale only when there is a meaningful midpoint, and label the color bar with the quantity and unit.

## Show what was measured

Give each axis a readable name and its actual unit with `hv.Dimension`. State the required DataFrame columns and units in a plotting helper's docstring. Use points for independent observations and lines when the order has meaning. Keep acquisition order in a sweep that doubles back. Leave missing measurements visible as gaps rather than drawing a continuous result across them.

Here is a two-trace example, assuming `plot_style.py` is in the project. Each row represents one frequency step in a synthetic sweep.

```python
import holoviews as hv
import pandas as pd

from plot_style import SERIES_COLORS, configure_bokeh_plots

configure_bokeh_plots()
sweep = pd.DataFrame({
    "frequency_mhz": [100, 110, 120, 130, 140, 150],
    "baseline_db": [-5, -3, -1, -2, -4, -7],
    "trial_db": [-6, -4, -2, -1, -3, -5],
})
x = hv.Dimension("frequency_mhz", label="Frequency", unit="MHz")
baseline = hv.Curve(sweep, x, hv.Dimension("baseline_db", label="Gain", unit="dB"),
                    label="Baseline").opts(color=SERIES_COLORS[0])
trial = hv.Curve(sweep, x, hv.Dimension("trial_db", label="Gain", unit="dB"),
                 label="Trial").opts(color=SERIES_COLORS[1], line_dash="dashed")
figure = (baseline * trial).opts(title="Gain across the frequency sweep")
```

In a notebook, display `figure`. For an interactive file that opens offline, use `hv.save(figure, "gain.html", resources="inline")`. Before delivery, render the figure with representative data. Check the axis labels and units, the trace-to-legend mapping, and whether the ranges support the intended comparison. For a report, check readability at the size the reader will see.
