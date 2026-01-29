# app/ui/tabs/wind_tab.py

from tkinter import ttk
from typing import Optional

from app.models.weather_metric import WeatherMetric
from app.ui.components.graph_panel import GraphPanel
from app.ui.components.stats_panel import StatsPanel


class WindTab(ttk.Frame):
    """
    Tab for displaying wind data.
    Shows:
    - Wind speed trend (30 days)
    - Wind speed stats (current / avg / min / max)
    - Wind direction (current only)
    """

    def __init__(self, parent, metric: Optional[WeatherMetric] = None, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)

        self.metric = metric
        self.wind_direction = None

        # -------- Graph --------
        self.graph = GraphPanel(
            self,
            title="Wind Speed - Last 30 Days",
            ylabel="km/h"
        )
        self.graph.pack(fill="both", expand=True, padx=10, pady=10)

        # -------- Stats --------
        self.stats_panel = StatsPanel(self, metric=self.metric)
        self.stats_panel.pack(anchor="e", padx=10, pady=(0, 5))

        # -------- Wind Direction --------
        self.direction_label = ttk.Label(
            self,
            text="Wind Direction: --°",
            font=("Segoe UI", 10, "bold")
        )
        self.direction_label.pack(anchor="e", padx=10, pady=(0, 10))

        if self.metric:
            self.update_metric(self.metric, None)

    def update_metric(
        self,
        metric: WeatherMetric,
        wind_direction: Optional[float]
    ):
        """
        Update wind speed graph, stats and wind direction.
        """
        self.metric = metric
        self.wind_direction = wind_direction

        # Update stats
        self.stats_panel.update_metric(metric)

        # Update graph
        if metric.has_data():
            self.graph.plot(metric.dates, metric.values)
        else:
            self.graph.clear()

        # Update wind direction (current only)
        if wind_direction is not None:
            self.direction_label.config(
                text=f"Wind Direction: {wind_direction}°"
            )
        else:
            self.direction_label.config(
                text="Wind Direction: --°"
            )
