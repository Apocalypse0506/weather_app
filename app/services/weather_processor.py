# app/services/weather_processor.py

from typing import Dict, Optional
import pandas as pd

from app.models.weather_metric import WeatherMetric


def _safe_series(series: Optional[pd.Series]) -> pd.Series:
    if series is None:
        return pd.Series(dtype=float)
    return series.dropna()


def _build_metric(
    name: str,
    df: pd.DataFrame,
    column: str,
    unit: str
) -> WeatherMetric:
    if column not in df.columns:
        return WeatherMetric(name=name, dates=[], values=[], unit=unit)

    series = _safe_series(df[column])

    if series.empty:
        return WeatherMetric(name=name, dates=[], values=[], unit=unit)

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


def _extract_current_value(
    df: pd.DataFrame,
    column: str
) -> Optional[float]:
    if column not in df.columns:
        return None

    series = df[column].dropna()
    if series.empty:
        return None

    return round(series.iloc[-1], 2)


def process_weather_data(df: pd.DataFrame) -> Dict[str, object]:
    """
    Process raw Meteostat dataframe and return structured weather metrics.
    """
    metrics = {}

    metrics["temperature"] = _build_metric(
        name="Temperature",
        df=df,
        column="tavg",
        unit="°C"
    )

    metrics["wind_speed"] = _build_metric(
        name="Wind Speed",
        df=df,
        column="wspd",
        unit="km/h"
    )

    metrics["precipitation"] = _build_metric(
        name="Precipitation",
        df=df,
        column="prcp",
        unit="mm"
    )

    metrics["pressure"] = _build_metric(
        name="Pressure",
        df=df,
        column="pres",
        unit="hPa"
    )

    metrics["sunshine"] = _build_metric(
        name="Sunshine",
        df=df,
        column="tsun",
        unit="min"
    )

    # Wind direction → current only
    metrics["wind_direction"] = _extract_current_value(
        df=df,
        column="wdir"
    )

    return metrics
