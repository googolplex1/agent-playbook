"""Shared HoloViews defaults for Bokeh figures."""

import holoviews as hv  # type: ignore[import-untyped]
from bokeh.palettes import interp_palette

SERIES_COLORS = ("#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9")
PLOT_WIDTH = 1200
PLOT_HEIGHT = 550


def failure_count_palette(tested: int) -> list[str]:
    """Return one color per failure count (0..tested) for a fixed-size device sample.

    All devices failing takes precedence over one failure. Use this scale only
    for complete pass/fail outcomes; label unavailable points "No data".
    """
    if tested < 1:
        raise ValueError("A failure-count scale needs at least one tested device.")
    green, yellow, purple = "#16804B", "#F5D547", "#692D84"
    if tested == 1:
        return [green, purple]
    orange_to_red = interp_palette(("#F59341", "#B22222"), tested - 2)
    return [green, yellow, *orange_to_red, purple]


def layout_panel_size(
    columns: int, available_width: int = PLOT_WIDTH
) -> tuple[int, int]:
    """Return a starting width and height in pixels for one panel in a layout row."""
    if columns < 1:
        raise ValueError("A layout needs at least one column.")
    panel_width = (available_width - 20 * (columns - 1)) // columns
    if panel_width <= 0:
        raise ValueError("The available width must leave room for each panel.")
    panel_height = min(PLOT_HEIGHT, max(280, round(panel_width * 0.58)))
    return panel_width, panel_height


def configure_bokeh_plots() -> None:
    """Set session-wide plot defaults. Call once at notebook or application startup."""
    hv.extension("bokeh")
    hv.Dimension.unit_format = " in {unit}"
    frame = {
        "width": PLOT_WIDTH,
        "height": PLOT_HEIGHT,
        "bgcolor": "white",
        "show_grid": True,
        "gridstyle": {"grid_line_color": "#E2E6EA"},
        "fontsize": {
            "title": "14pt",
            "labels": "11pt",
            "xticks": "9pt",
            "yticks": "9pt",
            "legend": "9pt",
        },
        "toolbar": "above",
    }
    colors = hv.Cycle(list(SERIES_COLORS))
    hv.opts.defaults(
        hv.opts.Curve(**frame, color=colors, line_width=2.5, tools=["hover"]),
        hv.opts.Scatter(**frame, color=colors, size=7, tools=["hover"]),
        hv.opts.Points(**frame, color=colors, size=7, tools=["hover"]),
        hv.opts.Bars(**frame, color=colors, tools=["hover"]),
        hv.opts.HeatMap(**frame, cmap="Viridis", colorbar=True, tools=["hover"]),
        hv.opts.QuadMesh(**frame, cmap="Viridis", colorbar=True, tools=["hover"]),
        hv.opts.Image(**frame, cmap="Viridis", colorbar=True, tools=["hover"]),
        hv.opts.Area(**frame),
        hv.opts.Spread(**frame),
        hv.opts.ErrorBars(**frame),
        hv.opts.Histogram(**frame),
        hv.opts.BoxWhisker(**frame),
        hv.opts.Violin(**frame),
        hv.opts.Distribution(**frame),
        hv.opts.Overlay(**frame, legend_position="right"),
        hv.opts.NdOverlay(**frame, legend_position="right"),
        backend="bokeh",
    )
