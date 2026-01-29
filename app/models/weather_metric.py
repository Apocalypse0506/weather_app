# app/models/weather_metric.py

from typing import List, Optional


class WeatherMetric:
    """
    Generic model to represent a weather metric such as
    temperature, humidity, or wind speed.
    """

    def __init__(
        self,
        name: str,
        dates: List[str],
        values: List[float],
        unit: str,
        current: Optional[float] = None,
        average: Optional[float] = None,
        minimum: Optional[float] = None,
        maximum: Optional[float] = None,
    ):
        self.name = name              # e.g. "Temperature"
        self.dates = dates            # list of date strings
        self.values = values          # list of values (30 days)
        self.unit = unit              # °C, %, km/h

        self.current = current        # latest available value
        self.average = average
        self.minimum = minimum
        self.maximum = maximum

    def has_data(self) -> bool:
        """Check if metric contains usable data."""
        return bool(self.dates) and bool(self.values)

    def __repr__(self) -> str:
        return (
            f"WeatherMetric(name={self.name}, "
            f"current={self.current}{self.unit}, "
            f"avg={self.average}{self.unit}, "
            f"min={self.minimum}{self.unit}, "
            f"max={self.maximum}{self.unit})"
        )
