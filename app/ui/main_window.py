# app/ui/main_window.py

import tkinter as tk
from tkinter import ttk, messagebox

from app.ui.search_panel import SearchPanel

from app.services.meteostat_service import fetch_current_wind_direction
from app.services.meteostat_service import fetch_weather_data
from app.services.weather_processor import process_weather_data

from app.ui.tabs.temperature_tab import TemperatureTab
from app.ui.tabs.wind_tab import WindTab
from app.ui.tabs.precipitation_tab import PrecipitationTab
from app.ui.tabs.pressure_tab import PressureTab
from app.ui.tabs.sunshine_tab import SunshineTab


class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Weather App")
        self.geometry("1000x650")

        # -------- Search Panel --------
        self.search_panel = SearchPanel(self, on_search=self.on_city_search)
        self.search_panel.pack(fill="x", padx=10, pady=10)

        # -------- Notebook --------
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        # -------- Tabs --------
        self.temperature_tab = TemperatureTab(self.notebook)
        self.wind_tab = WindTab(self.notebook)
        self.precipitation_tab = PrecipitationTab(self.notebook)
        self.pressure_tab = PressureTab(self.notebook)
        self.sunshine_tab = SunshineTab(self.notebook)

        self.notebook.add(self.temperature_tab, text="Temperature")
        self.notebook.add(self.wind_tab, text="Wind")
        self.notebook.add(self.precipitation_tab, text="Precipitation")
        self.notebook.add(self.pressure_tab, text="Pressure")
        self.notebook.add(self.sunshine_tab, text="Sunshine")

    # -----------------------------------------
    # Event handlers
    # -----------------------------------------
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
        wind_dir = fetch_current_wind_direction(city_name)

        # -------- Route metrics to tabs --------
        if metrics.get("temperature"):
            self.temperature_tab.update_metric(metrics["temperature"])

        if metrics.get("wind_speed"):
            self.wind_tab.update_metric(metrics["wind_speed"],wind_dir)   

        if metrics.get("precipitation"):
            self.precipitation_tab.update_metric(metrics["precipitation"])

        if metrics.get("pressure"):
            self.pressure_tab.update_metric(metrics["pressure"])

        if metrics.get("sunshine"):
            self.sunshine_tab.update_metric(metrics["sunshine"])
