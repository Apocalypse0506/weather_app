"""
Centralized error handling utilities.
Provides user-friendly error messages for the application.
"""


class WeatherAppError(Exception):
    """Base exception class for the weather application."""
    pass


class DataNotAvailableError(WeatherAppError):
    """Raised when weather data is unavailable for the given request."""
    pass


class InvalidCityError(WeatherAppError):
    """Raised when the user enters an unsupported or invalid city."""
    pass


def get_user_friendly_message(error: Exception) -> str:
    """
    Convert internal exceptions into user-friendly messages.

    Parameters:
        error (Exception): The caught exception

    Returns:
        str: Message suitable for display in the GUI
    """
    if isinstance(error, InvalidCityError):
        return "Selected city is not supported for historical weather data."

    if isinstance(error, DataNotAvailableError):
        return "Weather data is not available for the selected date range."

    return "An unexpected error occurred. Please try again."
