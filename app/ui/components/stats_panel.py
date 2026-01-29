# app/ui/components/stats_panel.py

import tkinter as tk
from tkinter import ttk
from typing import Optional

from app.models.weather_metric import WeatherMetric


class StatsPanel(ttk.Frame):
    """
    Reusable UI component to display
    current, average, minimum and maximum values
    for a weather metric.
    """

    def __init__(self, parent, metric: Optional[WeatherMetric] = None, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)

        self.metric = metric

        # Title label (e.g., Temperature Stats)
        self.title_label = ttk.Label(self, text="", font=("Segoe UI", 11, "bold"))
        self.title_label.grid(row=0, column=0, columnspan=2, pady=(0, 8))

        # Labels
        self.current_label = ttk.Label(self, text="Current:")
        self.avg_label = ttk.Label(self, text="Average:")
        self.min_label = ttk.Label(self, text="Minimum:")
        self.max_label = ttk.Label(self, text="Maximum:")

        self.current_value = ttk.Label(self, text="--")
        self.avg_value = ttk.Label(self, text="--")
        self.min_value = ttk.Label(self, text="--")
        self.max_value = ttk.Label(self, text="--")

        # Layout
        self.current_label.grid(row=1, column=0, sticky="w", padx=5, pady=2)
        self.current_value.grid(row=1, column=1, sticky="e", padx=5, pady=2)

        self.avg_label.grid(row=2, column=0, sticky="w", padx=5, pady=2)
        self.avg_value.grid(row=2, column=1, sticky="e", padx=5, pady=2)

        self.min_label.grid(row=3, column=0, sticky="w", padx=5, pady=2)
        self.min_value.grid(row=3, column=1, sticky="e", padx=5, pady=2)

        self.max_label.grid(row=4, column=0, sticky="w", padx=5, pady=2)
        self.max_value.grid(row=4, column=1, sticky="e", padx=5, pady=2)

        if self.metric:
            self.update_metric(self.metric)

    def update_metric(self, metric: WeatherMetric):
        """Update displayed values using a WeatherMetric object."""
        self.metric = metric
        unit = metric.unit

        self.title_label.config(text=f"{metric.name} Statistics")

        self.current_value.config(
            text=self._format_value(metric.current, unit)
        )
        self.avg_value.config(
            text=self._format_value(metric.average, unit)
        )
        self.min_value.config(
            text=self._format_value(metric.minimum, unit)
        )
        self.max_value.config(
            text=self._format_value(metric.maximum, unit)
        )

    @staticmethod
    def _format_value(value, unit: str) -> str:
        if value is None:
            return "--"
        return f"{value:.1f} {unit}"
