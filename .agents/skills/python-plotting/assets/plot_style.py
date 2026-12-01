"""Shared HoloViews defaults for Bokeh figures."""

import holoviews as hv  # type: ignore[import-untyped]

SERIES_COLORS = ("#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9")


def configure_bokeh_plots() -> None:
    """Set session-wide plot defaults. Call once at notebook or application startup."""
    hv.extension("bokeh")
    frame = {
        "width": 760,
        "height": 420,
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
        hv.opts.Bars(**frame, color=colors, tools=["hover"]),
        hv.opts.HeatMap(**frame, cmap="Viridis", colorbar=True, tools=["hover"]),
        hv.opts.Image(**frame, cmap="Viridis", colorbar=True, tools=["hover"]),
        hv.opts.Overlay(**frame, legend_position="right"),
        hv.opts.NdOverlay(**frame, legend_position="right"),
        backend="bokeh",
    )
