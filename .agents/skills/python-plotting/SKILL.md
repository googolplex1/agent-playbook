---
name: python-plotting
description: Use when creating, styling, or reviewing Python plots of measurement data, including requests that name no plotting library. Defaults to HoloViews and hvPlot; follows a project's own plotting helpers or pandas accessors where they exist. Covers heatmap color scales, device failure grids, grouped traces, uncertainty, HoloMaps, and layouts.
---

# Plot with HoloViews

Use the project's plotting helpers and style if it has them. Otherwise, start with HoloViews and the Bokeh backend. [Preview the default style](assets/preview.png).

For DataFrames, look at nearby plots and imports first. A project may register a pandas accessor that already knows how to draw the requested plot. Use its documented method if it fits. Otherwise prefer `df.hvplot` for ordinary DataFrame plots; `import hvplot.pandas  # noqa: F401` registers it. Use HoloViews elements directly when that makes a composition clearer.

## Set the style once

Use [plot_style.py](assets/plot_style.py) as the starting point for the project's plotting module. Import it from the project, not from an agent installation path. For a one-file deliverable, include the relevant settings in that file. Call `configure_bokeh_plots()` once in the notebook or application that owns the session. A library helper should return a HoloViews object and leave display, export, and global settings to its caller.

The preset uses a white background, a light grid, and the same type sizes across figures. `configure_bokeh_plots()` names each element type it styles. If a plot renders at a different size or without the grid, add its element type to that list instead of styling the one plot. Keep the visual meaning consistent too: assign colors by series name before filtering, so hiding device A never changes device B's color.

## Choose the heatmap by the question

| What does the reader need to see? | Color choice |
| --- | --- |
| Where is the measurement larger or smaller? | Use **Viridis** for an ordinary magnitude. Label the color bar with the quantity and unit. Fix `clim=(low, high)` across comparable panels and slider frames; mark values outside those limits if any are clipped. |
| Which side of a reference is the reading on? | Use a diverging scale with its neutral color at the **reference**, e.g. signed error with symmetric limits around zero. For wrapped phase use a cyclic scale: −180° and +180° represent the same angle. |
| Is there more or less margin to a stated limit? | A red–yellow–green scale is an option when the preferred direction **and** the midpoint have engineering meaning. In HoloViews, `RdYlGn` puts green at the high end, `RdYlGn_r` at the low end. Label the limit and direction. Prefer a sequential map with a marked limit, or a labeled blue–orange diverging map, if readers would otherwise need to tell red from green. |
| How many devices failed at each setting? | For a complete set of `n` device outcomes, use **discrete** colors: green when all passed; yellow when **one failed and all others passed**; orange through red for 2 through `n−1` failures; purple when all failed. **1/1 is purple.** Give an unavailable point a neutral fill labeled **No data**. Print `failed/tested` so the result survives a screenshot in grayscale. |

Supply current is a common case where red–yellow–green misleads, because lower is not always better. Ask what the device must do while drawing that current. A device that never starts may draw the least current; a bias with a target window can be wrong at either end. Show raw current in Viridis in those cases. If the task is compliance, mark the valid window or show signed margin to the nearest limit. Never let the midpoint of the observed range invent a boundary.

Use the failure colors to report observations, not to set an acceptance rule. Whether a single failure is tolerable comes from the test plan. Count devices, not attempts. If one device failed, two passed and a fourth result is missing, label the cell **Incomplete: 3/4 results** and report the known outcomes; yellow would claim the fourth passed. When complete groups differ in size, compare failure fractions on a common scale and retain `failed/tested`: 2/4 and 2/40 are different results. If the plot is labeled yield, use the **pass** fraction. A small sample with zero observed failures does not establish a zero population failure rate.

See [measurement plot recipes and sources](references/measurement-plots.md) for a labeled failure grid, a limit-centered heatmap, and the basis for these choices.

## Make traces recognizable

Start with solid lines and distinct colors for peer series. Avoid pale gray for data the reader needs to follow; it can look like the grid once every other trace is hidden. Gray can be useful for context, such as a labeled nominal curve behind two measured traces. Check it on its own if it can be selected on its own.

Give each line style one job. For example, use the same device color in both sweep directions and use solid for rising, dashed for falling. Set `color=device_colors[device]` and `line_dash=sweep_dashes[direction]` on each curve; keep both mappings fixed across panels. Label the two encodings. If device identity must survive grayscale, add direct labels, sparse distinct markers, or a panel per device. On short, overlapping segments a dash may never repeat. Split the panel before adding a fourth subtly different dash.

## Show what was measured

Label each measured axis **Quantity in unit**, such as `Frequency in MHz` or `Gain in dB`. Leave off “in” for counts, categories, and other dimensions without a unit. Give HoloViews the quantity name and unit separately; the preset joins them. For accessors that supply their own axis strings, check the rendered labels and override them if needed.

Choose a unit that makes the tick values easy to read. Show a 100–150 MHz sweep as `100` to `150`, rather than `100000000` Hz, `0.10` GHz, or ticks with a `×10⁸` multiplier. Convert the **values** in a derived column as well as setting the unit. Use one scale across related traces, frames, and panels so switching views does not change what the numbers mean.

State the required DataFrame columns and units in a plotting helper's docstring. Use points for independent observations and lines when the order has meaning. Keep acquisition order in a sweep that doubles back. Leave missing measurements visible as gaps rather than drawing a continuous result across them.

Start bars at zero when their lengths encode amounts. For ripple on a 1 V rail, a line plot from 0.99 to 1.01 V can show variation a zero-based axis would hide. Keep that range visible and fixed across the traces being compared. Use a log axis for ratios or decades of positive values; account for zeros or negative readings explicitly rather than silently dropping them.

For repeated measurements, say what each point and band represents. With a few devices, show the individual results. “Mean ± 1 SD across six devices” describes device spread; a confidence interval on the mean answers a different question. Ten reads of one device do not make ten devices. Label specification limits separately from uncertainty bands. If reporting expanded measurement uncertainty, give the coverage factor `k`.

Write a short, one-line **Title Case** title. Capitalize the main words; leave articles, conjunctions, and prepositions of up to four letters, such as “a,” “of,” and “with,” lowercase unless they start or end the title. Preserve acronyms and identifiers. If operating conditions matter, put them on a second line in ordinary case, for example `Receiver Sensitivity\nVcc: 1 V`.

Here is a two-trace example, assuming `plot_style.py` is in the project. Each row represents one frequency step in a synthetic sweep.

```python
import holoviews as hv
import hvplot.pandas  # noqa: F401
import pandas as pd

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
).opts(color=SERIES_COLORS[1])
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
