# app/ui/main_window.py

import tkinter as tk
from tkinter import ttk, messagebox

from app.ui.search_panel import SearchPanel

from app.services.meteostat_service import fetch_weather_data
from app.services.weather_processor import process_weather_data

from app.ui.tabs.temperature_tab import TemperatureTab
from app.ui.tabs.wind_tab import WindTab


class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Weather App")
        self.geometry("900x600")

        # ---------------- Search Panel ----------------
        self.search_panel = SearchPanel(self, on_search=self.on_city_search)
        self.search_panel.pack(fill="x", padx=10, pady=10)

        # ---------------- Notebook ----------------
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        # Tabs
        self.temperature_tab = TemperatureTab(self.notebook)
        self.wind_tab = WindTab(self.notebook)

        self.notebook.add(self.temperature_tab, text="Temperature")
        self.notebook.add(self.wind_tab, text="Wind")

    def on_city_search(self, city_name: str):
        if not city_name:
            return

        df = fetch_weather_data(city_name)
        if df is None:
            messagebox.showerror(
                "Error",
                f"Could not fetch weather data for '{city_name}'."
            )
            return

        metrics = process_weather_data(df)

        if metrics.get("temperature"):
            self.temperature_tab.update_metric(metrics["temperature"])

        if metrics.get("wind"):
            self.wind_tab.update_metric(metrics["wind"])
