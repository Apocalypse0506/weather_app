"""
Date utility functions for calculating historical weather ranges.
"""

from datetime import datetime, timedelta

from app.config.settings import (
    HISTORY_DAYS_PRIMARY,
    HISTORY_DAYS_FALLBACK,
)


def get_date_range(preferred_days: int = HISTORY_DAYS_PRIMARY) -> tuple:
    """
    Calculate date range ending today for historical weather data.

    Parameters:
        preferred_days (int): Number of days to look back from today

    Returns:
        tuple: (start_date, end_date) as datetime objects
    """
    end_date = datetime.today()
    start_date = end_date - timedelta(days=preferred_days)

    return start_date, end_date


def get_fallback_date_range() -> tuple:
    """
    Calculate fallback date range when full history is not available.

    Returns:
        tuple: (start_date, end_date) as datetime objects
    """
    return get_date_range(HISTORY_DAYS_FALLBACK)
