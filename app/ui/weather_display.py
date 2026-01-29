"""
Weather display panel.
Shows textual weather information for the selected city.
"""

import tkinter as tk

from app.config.settings import HEADER_FONT
from app.utils.temperature_utils import format_temperature


class WeatherDisplay(tk.Frame):
    """
    UI panel for displaying weather summary information.
    """

    def __init__(self, parent):
        super().__init__(parent, relief=tk.GROOVE, borderwidth=2, padx=10, pady=10)
        self._build_widgets()

    def _build_widgets(self):
        """
        Create display labels.
        """
        self.city_label = tk.Label(self, text="City: —", font=HEADER_FONT)
        self.city_label.pack(anchor="w")

        self.avg_temp_label = tk.Label(self, text="Average Temperature: —")
        self.avg_temp_label.pack(anchor="w")

        self.min_temp_label = tk.Label(self, text="Min Temperature: —")
        self.min_temp_label.pack(anchor="w")

        self.max_temp_label = tk.Label(self, text="Max Temperature: —")
        self.max_temp_label.pack(anchor="w")

    def update_display(self, city_name: str, daily_weather: list):
        """
        Update displayed weather information.

        Parameters:
            city_name (str): Name of the city
            daily_weather (list): List of DailyWeather objects
        """
        if not daily_weather:
            return

        # Use most recent day's data
        latest_weather = daily_weather[-1]

        self.city_label.config(text=f"City: {city_name.title()}")

        self.avg_temp_label.config(
            text=f"Average Temperature: "
                 f"{format_temperature(latest_weather.avg_temp)}"
        )

        self.min_temp_label.config(
            text=f"Min Temperature: "
                 f"{format_temperature(latest_weather.min_temp)}"
        )

        self.max_temp_label.config(
            text=f"Max Temperature: "
                 f"{format_temperature(latest_weather.max_temp)}"
        )
