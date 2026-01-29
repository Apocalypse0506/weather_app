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
    city_location = resolve_city(city_name)

    if not city_location:
        return None

    try:
        # ✅ city_location is a tuple: (latitude, longitude)
        latitude, longitude = city_location

        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)

        location = Point(latitude, longitude)

        data = Daily(location, start_date, end_date)
        df = data.fetch()

        if df.empty:
            return None

        # Ensure required columns exist
        required_columns = ["tavg", "tmin", "tmax", "wspd"]
        for col in required_columns:
            if col not in df.columns:
                df[col] = pd.NA

        return df

    except Exception as e:
        print(f"[Meteostat Service] Error fetching data: {e}")
        return None
