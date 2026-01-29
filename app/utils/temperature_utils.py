"""
Temperature utility functions.
All temperature handling is standardized to Celsius.
"""

from app.config.settings import TEMPERATURE_UNIT


def format_temperature(value: float, precision: int = 1) -> str:
    """
    Format temperature value with unit.

    Parameters:
        value (float): Temperature value
        precision (int): Decimal precision

    Returns:
        str: Formatted temperature string
    """
    if value is None:
        return "N/A"

    rounded_value = round(value, precision)
    return f"{rounded_value}°{TEMPERATURE_UNIT}"


def round_temperature(value: float, precision: int = 1) -> float:
    """
    Round temperature to given precision.

    Parameters:
        value (float): Temperature value
        precision (int): Decimal precision

    Returns:
        float: Rounded temperature
    """
    if value is None:
        return None

    return round(value, precision)
