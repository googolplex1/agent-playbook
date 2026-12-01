---
name: python-plotting
description: Use when creating, styling, or reviewing Python plots with HoloViews, hvPlot, or project-specific pandas accessors. Apply a consistent style to single plots, HoloMaps, and layouts.
---

# Plot with HoloViews

Use the project's plotting helpers and style if it has them. Otherwise, start with HoloViews and the Bokeh backend. [Preview the default style](assets/preview.png).

For DataFrames, look at nearby plots and imports first. A project may register a pandas accessor that already knows how to draw the requested plot. Use its documented method if it fits. Otherwise prefer `df.hvplot` for ordinary DataFrame plots; `from hvplot import pandas  # noqa: F401` registers it. Use HoloViews elements directly when that makes a composition clearer.

## Set the style once

Use [plot_style.py](assets/plot_style.py) as the starting point for the project's plotting module. Import it from the project, not from an agent installation path. For a one-file deliverable, include the relevant settings in that file. Call `configure_bokeh_plots()` once in the notebook or application that owns the session. A library helper should return a HoloViews object and leave display, export, and global settings to its caller.

The preset uses a white background, a light grid, and the same type sizes across figures. Give each named series a stable color: filtering out one device must not change another device's color. Assign colors by name when comparing plots; use a different dash or marker as well when the distinction matters. Use a sequential color scale for magnitudes. Use a diverging scale only when there is a meaningful midpoint, and label the color bar with the quantity and unit.

## Show what was measured

Label each measured axis **Quantity in unit**, such as `Frequency in MHz` or `Gain in dB`. Leave off “in” for counts, categories, and other dimensions without a unit. Give HoloViews the quantity name and unit separately; the preset joins them. For accessors that supply their own axis strings, check the rendered labels and override them if needed.

Choose a unit that makes the tick values easy to read. Show a 100–150 MHz sweep as `100` to `150`, rather than `100000000` Hz, `0.10` GHz, or ticks with a `×10⁸` multiplier. Convert the **values** in a derived column as well as setting the unit. Use one scale across related traces, frames, and panels so switching views does not change what the numbers mean.

State the required DataFrame columns and units in a plotting helper's docstring. Use points for independent observations and lines when the order has meaning. Keep acquisition order in a sweep that doubles back. Leave missing measurements visible as gaps rather than drawing a continuous result across them.

Write a short, one-line **Title Case** title. Capitalize the main words; leave short articles, conjunctions, and prepositions such as “a,” “of,” and “with” lowercase unless they start or end the title. Preserve acronyms and identifiers. If operating conditions matter, put them on a second line in ordinary case, for example `Receiver Sensitivity\nVcc: 1 V`.

Here is a two-trace example, assuming `plot_style.py` is in the project. Each row represents one frequency step in a synthetic sweep.

```python
import holoviews as hv
import pandas as pd
from hvplot import pandas  # noqa: F401

from plot_style import SERIES_COLORS, configure_bokeh_plots

configure_bokeh_plots()
sweep = pd.DataFrame({
    "frequency_hz": [100e6, 110e6, 120e6, 130e6, 140e6, 150e6],
    "baseline_db": [-5, -3, -1, -2, -4, -7],
    "trial_db": [-6, -4, -2, -1, -3, -5],
})
display_data = sweep.assign(frequency_mhz=sweep["frequency_hz"] / 1e6)
fields = {
    "frequency_mhz": hv.Dimension("frequency_mhz", label="Frequency", unit="MHz"),
    "baseline_db": hv.Dimension("baseline_db", label="Gain", unit="dB"),
    "trial_db": hv.Dimension("trial_db", label="Gain", unit="dB"),
}
baseline = display_data.hvplot.line(
    x="frequency_mhz", y="baseline_db", fields=fields, label="Baseline",
).opts(color=SERIES_COLORS[0])
trial = display_data.hvplot.line(
    x="frequency_mhz", y="trial_db", fields=fields, label="Trial",
).opts(color=SERIES_COLORS[1], line_dash="dashed")
figure = (baseline * trial).opts(title="Gain over Frequency")
```

## Keep screenshots self-contained

Single plots, including overlays, default to **1200 × 550 px**. In a HoloMap, include `{dimensions}` in the plot title so the current key values appear inside the figure. For example, with a mapping `frames` from temperature to curve:

```python
temperature = hv.Dimension("temperature_c", label="Temperature", unit="°C")
by_temperature = hv.HoloMap(frames, kdims=[temperature]).opts(
    title="Gain over Frequency\n{dimensions}"
)
```

Check at least two slider positions. If you extract one element to save it separately, or only have one frame, set its title explicitly from its key: the element alone cannot recover the slider context.

For a layout, put the comparison in the overall title and the varying conditions in each panel title. Prefer one parameter across columns and another down rows. If that produces tiny plots or a sparse grid, use fewer columns or split the figure. Size each **panel**, not just the outer layout. For example, given a sequence of `(temperature_c, curve)` pairs:

```python
from plot_style import layout_panel_size

columns = 2
width, height = layout_panel_size(columns)
panels = [
    curve.opts(title=f"Temperature: {temp} °C", width=width, height=height, clone=True)
    for temp, curve in temperature_curves
]
comparison = hv.Layout(panels).cols(columns).opts(title="Gain by Temperature")
```

The helper budgets 1200 px for the row by default: two columns start at 590 px per panel, three at 386 px. Adjust the row width or column count if labels or legends crowd the data.

In a notebook, display `figure`. For an offline HTML file, import `INLINE` from `bokeh.resources` and pass it to `hv.save(figure, "gain.html", resources=INLINE)`. Before delivery, render representative data. Check the units against the tick values, the legend against the traces, and the titles at the size the reader will see.
