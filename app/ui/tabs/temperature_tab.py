# app/ui/tabs/temperature_tab.py

import tkinter as tk
from tkinter import ttk
from typing import Optional

from app.models.weather_metric import WeatherMetric
from app.ui.components.stats_panel import StatsPanel


class TemperatureTab(ttk.Frame):
    """
    Tab UI for Temperature data.
    Shows:
    - Trend graph (placeholder for now)
    - Current / Avg / Min / Max stats
    """

    def __init__(self, parent, metric: Optional[WeatherMetric] = None, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)

        self.metric = metric

        # ---------- Layout Frames ----------
        self.graph_frame = ttk.Frame(self)
        self.stats_frame = ttk.Frame(self)

        self.graph_frame.pack(fill="both", expand=True, padx=10, pady=10)
        self.stats_frame.pack(fill="x", padx=10, pady=(0, 10))

        # ---------- Graph Placeholder ----------
        self.graph_placeholder = ttk.Label(
            self.graph_frame,
            text="Temperature graph will appear here",
            anchor="center"
        )
        self.graph_placeholder.pack(fill="both", expand=True)

        # ---------- Stats Panel ----------
        self.stats_panel = StatsPanel(self.stats_frame, metric=self.metric)
        self.stats_panel.pack(anchor="e")

    def update_metric(self, metric: WeatherMetric):
        """Update the tab with new temperature data."""
        self.metric = metric
        self.stats_panel.update_metric(metric)
