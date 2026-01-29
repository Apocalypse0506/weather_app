# app/ui/tabs/precipitation_tab.py

from tkinter import ttk
from typing import Optional

from app.models.weather_metric import WeatherMetric
from app.ui.components.graph_panel import GraphPanel
from app.ui.components.stats_panel import StatsPanel


class PrecipitationTab(ttk.Frame):
    """
    Tab for displaying precipitation data.
    Shows:
    - 30 day precipitation trend
    - Current / Average / Min / Max
    """

    def __init__(self, parent, metric: Optional[WeatherMetric] = None, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)

        self.metric = metric

        # -------- Graph --------
        self.graph = GraphPanel(
            self,
            title="Precipitation - Last 30 Days",
            ylabel="mm"
        )
        self.graph.pack(fill="both", expand=True, padx=10, pady=10)

        # -------- Stats --------
        self.stats_panel = StatsPanel(self, metric=self.metric)
        self.stats_panel.pack(anchor="e", padx=10, pady=(0, 10))

        if self.metric:
            self.update_metric(self.metric)

    def update_metric(self, metric: WeatherMetric):
        """
        Update precipitation graph and stats.
        """
        self.metric = metric
        self.stats_panel.update_metric(metric)

        if metric.has_data():
            self.graph.plot(metric.dates, metric.values)
        else:
            self.graph.clear()
