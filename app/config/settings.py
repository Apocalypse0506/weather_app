"""
Global application settings and constants
"""

# -----------------------------
# Application Information
# -----------------------------
APP_TITLE = "Historical Weather Analysis App"
APP_WIDTH = 900
APP_HEIGHT = 600


# -----------------------------
# Weather Data Settings
# -----------------------------
# Temperature unit (Celsius only as per project requirement)
TEMPERATURE_UNIT = "C"

# Preferred number of historical days
HISTORY_DAYS_PRIMARY = 30

# Fallback if full history is not available
HISTORY_DAYS_FALLBACK = 10


# -----------------------------
# Graph Settings
# -----------------------------
GRAPH_TITLE = "Temperature Trend (Last 30 Days)"
GRAPH_X_LABEL = "Date"
GRAPH_Y_LABEL = "Temperature (°C)"


# -----------------------------
# UI Settings
# -----------------------------
DEFAULT_FONT = ("Segoe UI", 10)
HEADER_FONT = ("Segoe UI", 14, "bold")
