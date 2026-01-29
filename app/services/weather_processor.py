# app/services/weather_processor.py

from typing import Dict
import pandas as pd

from app.models.weather_metric import WeatherMetric


def _safe_series(series: pd.Series) -> pd.Series:
    """Drop NaNs and return a clean series."""
    if series is None:
        return pd.Series(dtype=float)
    return series.dropna()


def _build_metric(
    name: str,
    df: pd.DataFrame,
    column: str,
    unit: str
) -> WeatherMetric:
    """
    Build a WeatherMetric object from a dataframe column.
    """
    if column not in df.columns:
        return WeatherMetric(
            name=name,
            dates=[],
            values=[],
            unit=unit
        )

    series = _safe_series(df[column])

    if series.empty:
        return WeatherMetric(
            name=name,
            dates=[],
            values=[],
            unit=unit
        )

    dates = [d.strftime("%Y-%m-%d") for d in series.index]
    values = series.tolist()

    return WeatherMetric(
        name=name,
        dates=dates,
        values=values,
        unit=unit,
        current=values[-1],
        average=round(series.mean(), 2),
        minimum=round(series.min(), 2),
        maximum=round(series.max(), 2),
    )


def process_weather_data(df: pd.DataFrame) -> Dict[str, WeatherMetric]:
    """
    Process raw Meteostat dataframe and return weather metrics
    for temperature, humidity and wind speed.
    """
    metrics = {}

    # Temperature → use average temperature
    metrics["temperature"] = _build_metric(
        name="Temperature",
        df=df,
        column="tavg",
        unit="°C"
    )

    # Humidity → relative humidity
    metrics["humidity"] = _build_metric(
        name="Humidity",
        df=df,
        column="rhum",
        unit="%"
    )

    # Wind Speed
    metrics["wind"] = _build_metric(
        name="Wind Speed",
        df=df,
        column="wspd",
        unit="km/h"
    )

    return metrics
