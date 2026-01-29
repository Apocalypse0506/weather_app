# app/services/meteostat_service.py

from datetime import datetime, timedelta
from typing import Optional, Tuple

import pandas as pd
from meteostat import Daily, Hourly, Point

from app.data.city_resolver import resolve_city


def fetch_weather_data(
    city_name: str,
    days: int = 30
) -> Optional[pd.DataFrame]:
    """
    Fetch daily weather data (last 30 days) using Meteostat.
    """
    city_location = resolve_city(city_name)
    if not city_location:
        return None

    latitude, longitude = city_location
    location = Point(latitude, longitude)

    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)

    try:
        daily = Daily(location, start_date, end_date)
        df = daily.fetch()

        if df.empty:
            return None

        required_columns = [
            "tavg",
            "tmin",
            "tmax",
            "wspd",
            "prcp",
            "pres",
            "tsun",
        ]

        for col in required_columns:
            if col not in df.columns:
                df[col] = pd.NA

        return df

    except Exception as error:
        print(f"[Meteostat Service] Daily fetch error: {error}")
        return None


def fetch_current_wind_direction(
    city_name: str
) -> Optional[float]:
    """
    Fetch current wind direction using HOURLY data.
    """
    city_location = resolve_city(city_name)
    if not city_location:
        return None

    latitude, longitude = city_location
    location = Point(latitude, longitude)

    end_time = datetime.now()
    start_time = end_time - timedelta(hours=6)

    try:
        hourly = Hourly(location, start_time, end_time)
        df = hourly.fetch()

        if df.empty or "wdir" not in df.columns:
            return None

        series = df["wdir"].dropna()
        if series.empty:
            return None

        return round(series.iloc[-1], 2)

    except Exception as error:
        print(f"[Meteostat Service] Hourly wind direction error: {error}")
        return None
