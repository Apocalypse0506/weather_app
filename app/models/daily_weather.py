"""
Daily weather data model.
Represents weather information for a single day.
"""

from datetime import date


class DailyWeather:
    """
    Model representing daily weather details.
    """

    def __init__(
        self,
        weather_date: date,
        avg_temp: float,
        min_temp: float = None,
        max_temp: float = None,
    ):
        self.weather_date = weather_date
        self.avg_temp = avg_temp
        self.min_temp = min_temp
        self.max_temp = max_temp

    def __repr__(self) -> str:
        return (
            f"DailyWeather(date={self.weather_date}, "
            f"avg={self.avg_temp}, "
            f"min={self.min_temp}, "
            f"max={self.max_temp})"
        )
