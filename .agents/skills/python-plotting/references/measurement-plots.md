# Measurement plot recipes

## Show a threshold without inventing one

Suppose a device must deliver at least 10 mA under load. For this test, `measured − 10 mA` is signed margin: positive meets the minimum, negative misses it, and zero is the limit. The following example uses a fixed ±2 mA range across the sweep; the synthetic data fit inside it.

```python
import holoviews as hv

from plot_style import configure_bokeh_plots

configure_bokeh_plots()
margin = hv.Dimension("margin", label="Current margin", unit="mA")
cells = [(1, "A", -2), (2, "A", 0), (3, "A", 2)]
heat = hv.HeatMap(cells, kdims=["Step", "Mode"], vdims=[margin]).opts(
    cmap="RdYlGn", clim=(-2, 2), clabel="Current margin in mA",
    title="Current Margin Under Load\n0 mA = limit; higher is better",
)
values = hv.Labels(cells, kdims=["Step", "Mode"], vdims=[margin]).opts(
    text_color="black", background_fill_color="white",
)
margin_plot = (heat * values).opts(xticks=[1, 2, 3])
```

For a **maximum**, either plot the raw measurement with `RdYlGn_r` centered on the maximum, or compute `maximum − measured` and keep `RdYlGn` for the resulting margin. Reversing both the subtraction and the palette would mark the worse result green. For a dense grid where the numbers no longer fit, use Viridis for the measurement and mark the limit explicitly, for example with a labeled contour on a continuous, sufficiently sampled field. A contour between sparse categorical cells would imply measurements that do not exist.

## Show how many devices failed

![Device failure grid: 0/4 is green, 1/4 yellow, 2/4 orange, 3/4 red, 4/4 purple, and No data gray.](../assets/failure-grid.png)

Use this recipe when each available point summarizes a complete group of the same size. List the *planned* settings so a missing point still has a cell. Here `None` means no data point is available; it says nothing about whether a test ran. Never fill a missing count with zero. Draw an incomplete group the same way: give it the neutral fill and put a label such as “Incomplete: 3/4 results” where the count would go.

```python
import holoviews as hv
from bokeh.models import FixedTicker

from plot_style import configure_bokeh_plots, failure_count_palette

configure_bokeh_plots()
tested = 4
rows = [
    (1, "A", 0), (2, "A", 1), (3, "A", 2),
    (1, "B", 3), (2, "B", 4), (3, "B", None),
]
cells = [
    (step, mode, float("nan") if failed is None else failed)
    for step, mode, failed in rows
]
labels = [
    (step, mode, "No data" if failed is None else f"{failed}/{tested}")
    for step, mode, failed in rows
]
heat = hv.HeatMap(cells, kdims=["Step", "Mode"], vdims=["Failed"]).opts(
    cmap=failure_count_palette(tested), clim=(-0.5, tested + 0.5),
    clipping_colors={"NaN": "#E2E6EA"}, clabel="Failed devices",
    colorbar_opts={"ticker": FixedTicker(ticks=list(range(tested + 1)))},
)
counts = hv.Labels(labels, kdims=["Step", "Mode"], vdims=["Count"]).opts(
    text_color="black", background_fill_color="white",
)
failure_grid = (heat * counts).opts(
    title="Device Failures by Setting\nfailed/tested", xticks=[1, 2, 3],
)
```

The half-integer limits center each color on a whole count. Build the palette from the number tested, **never the largest failure count in the data**: a grid with at most 2/4 failures must not show purple. Validate aggregated inputs before plotting: both counts must be integers with `0 ≤ failed ≤ tested`. Use one agreed outcome per device and setting; if only pass counts are available, `failed = tested − passed` works only when every tested device has exactly one pass or fail outcome.

To compare groups of different sizes, draw one count grid per sample size, or map the failure fraction and label each cell with its counts. For a categorical overview across groups of different sizes, classify each cell against its own group: handle unavailable or incomplete data first, then check whether **all failed** before assigning yellow for **one failed and all others passed**. Keep 1/1 and 20/20 visibly labeled. If the question is how well either estimates a population rate, include a binomial interval when its sampling assumptions fit. For many devices, do not ask readers to distinguish dozens of orange shades; group counts into stated ranges or show failure fraction plus counts.

The printed counts carry this plot for readers who cannot tell the green from the red, and in a grayscale print, where the two come out as similar grays. If the grid is too dense for the counts to fit, split it into panels until they do, or show the failure fraction on a sequential scale.

## Evidence behind the choices

- [Crameri, Shephard & Heron, *The misuse of colour in science communication*](https://doi.org/10.1038/s41467-020-19160-7) show how uneven lightness creates apparent structure and why red and green can become indistinguishable. [ColorBrewer’s scheme guide](https://colorbrewer2.org/learnmore/schemes_full.html) explains why the lightest part of a diverging scale belongs at a meaningful break. The failure colors above are a local reporting convention, not a scale prescribed by either source.
- The [American Astronomical Society graphics guide](https://journals.aas.org/graphics-guide/) recommends distinguishing lines by more than color and checking dash patterns at the reduced figure size. Try the exported figure in grayscale and with a red–green color-vision simulation; hide all but one trace and check it against the grid. If the legend or hover is doing all the work, add a visible label or separate the traces.
- [Wilke, *Fundamentals of Data Visualization*, ch. 17](https://clauswilke.com/dataviz/proportional-ink.html) illustrates why truncating a bar changes its apparent magnitude. Use points or lines for small deviations around a nominal value; use a labeled difference from nominal if that is what the bars represent.
- [Cumming, Fidler & Vaux, *Error bars in experimental biology*](https://doi.org/10.1083/jcb.200611141) distinguish spread from precision of the mean and repeated readings from independent samples. [NIST Technical Note 1297, §7](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-7-reporting-uncertainty) explains how to report expanded measurement uncertainty and its coverage factor. A specification band, a confidence interval, and instrument uncertainty can look identical on a plot; give each its own label.
- The [NIST/SEMATECH Engineering Statistics Handbook, §7.2.4.1](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm) discusses Wilson and exact binomial intervals for a proportion defective. An observed device count is useful on its own; inferring yield from it also requires a sampling model.
