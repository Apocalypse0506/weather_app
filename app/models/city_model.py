"""
City data model.
Represents a city with its geographical coordinates.
"""


class City:
    """
    City model holding basic location information.
    """

    def __init__(self, name: str, latitude: float, longitude: float):
        self.name = name
        self.latitude = latitude
        self.longitude = longitude

    def __repr__(self) -> str:
        return (
            f"City(name='{self.name}', "
            f"latitude={self.latitude}, "
            f"longitude={self.longitude})"
        )
