"""
City resolver module.
Responsible for converting a city name into latitude and longitude
using predefined city dictionaries.
"""
from app.utils.error_handler import InvalidCityError
from app.data.cities import ALL_CITIES


class CityNotSupportedError(InvalidCityError):
    """Raised when a city is not found in the city registry."""
    pass


def resolve_city(city_name: str) -> tuple:
    """
    Resolve a city name to its latitude and longitude.

    Parameters:
        city_name (str): Name of the city entered by the user

    Returns:
        tuple: (latitude, longitude)

    Raises:
        CityNotSupportedError: If city is not available in the registry
    """
    if not city_name or not city_name.strip():
        raise CityNotSupportedError("City name cannot be empty.")

    normalized_name = city_name.strip().lower()

    if normalized_name not in ALL_CITIES:
        raise CityNotSupportedError(
            f"Historical data is not available for '{city_name}'."
        )

    return ALL_CITIES[normalized_name]
