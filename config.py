# Firebase database URL here
FIREBASE_DB_URL = ""

# Tolerance parameter for compare_faces() method
TOLERANCE = 0.3

# Resize ratio (Default: 1/4 aka 0.25)
FX = 0.25
FY = 0.25

# Resoultion for the cam (The resolution of the frame read)
VID_CAP_WIDTH = 640
VID_CAP_HEIGHT = 480

# Enabling this might cause in-correct detection / results?
# Let's disable this first and see how it would go
ENABLE_BEST_MATCH = False

# ----- Custom tkinter

# Modes: system (default), light, dark
APPEARENCE_MODE = "dark"

# Themes: blue (default), dark-blue, green
DEFAULT_COLOR_THEME = "blue"

LIGHT_THEME_INDEX = 0
DARK_THEME_INDEX = 1

LIGHT_THEME = False
THEME_INDEX = LIGHT_THEME_INDEX if (LIGHT_THEME) else DARK_THEME_INDEX

# For older version of ctk
# DARK_DEFAULT_BG_COLOR = "#2A2D2E"

# For newer version of ctk
DARK_DEFAULT_BG_COLOR = "#212325"

# -----

LISTBOX_BACKGROUND_COLOR = "gray10"