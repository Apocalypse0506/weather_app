"""
City to coordinate mappings for Meteostat usage.
Priority is given to Indian cities, followed by selected international cities.
"""

# -----------------------------
# Indian Cities (Primary Focus)
# -----------------------------
INDIAN_CITIES = {
    "delhi": (28.6139, 77.2090),
    "mumbai": (19.0760, 72.8777),
    "bengaluru": (12.9716, 77.5946),
    "chennai": (13.0827, 80.2707),
    "kolkata": (22.5726, 88.3639),
    "hyderabad": (17.3850, 78.4867),
    "pune": (18.5204, 73.8567),
    "ahmedabad": (23.0225, 72.5714),
    "jaipur": (26.9124, 75.7873),
    "kochi": (9.9312, 76.2673),
    "trivandrum": (8.5241, 76.9366),
    "coimbatore": (11.0168, 76.9558),
    "madurai": (9.9252, 78.1198),
    "trichy": (10.7905, 78.7047),
    "salem": (11.6643, 78.1460),
}


# ---------------------------------
# International Cities (Secondary)
# ---------------------------------
INTERNATIONAL_CITIES = {
    "new york": (40.7128, -74.0060),
    "london": (51.5074, -0.1278),
    "paris": (48.8566, 2.3522),
    "tokyo": (35.6895, 139.6917),
    "sydney": (-33.8688, 151.2093),
    "dubai": (25.2048, 55.2708),
    "singapore": (1.3521, 103.8198),
}


# -----------------------------
# Combined Lookup Dictionary
# -----------------------------
ALL_CITIES = {**INDIAN_CITIES, **INTERNATIONAL_CITIES}
