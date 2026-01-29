# app/services/meteostat_service.py

from datetime import datetime, timedelta
from typing import Optional

import pandas as pd
from meteostat import Daily, Point

from app.data.city_resolver import resolve_city


def fetch_weather_data(
    city_name: str,
    days: int = 30
) -> Optional[pd.DataFrame]:
    """
    Fetch historical weather data for a city using Meteostat.

    Returns a pandas DataFrame with columns:
    - tavg (°C)
    - tmin (°C)
    - tmax (°C)
    - rhum (%)
    - wspd (km/h)
    """
    city = resolve_city(city_name)
    if not city:
        return None

    # Date range
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)

    location = Point(city.latitude, city.longitude)

    try:
        data = Daily(location, start_date, end_date)
        df = data.fetch()

        if df.empty:
            return None

        # Ensure required columns exist (even if empty)
        required_columns = ["tavg", "tmin", "tmax", "rhum", "wspd"]
        for col in required_columns:
            if col not in df.columns:
                df[col] = pd.NA

        return df

    except Exception as e:
        # Let higher layers decide how to show errors
        print(f"[Meteostat Service] Error fetching data: {e}")
        return None
