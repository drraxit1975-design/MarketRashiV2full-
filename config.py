"""
Configuration settings for NSE Astrology App
Copy-paste this entire file
"""

# House system options
HOUSE_SYSTEMS = {
    'P': 'Placidus (Default)',
    'W': 'Whole Sign',
    'S': 'Sripati',
    'C': 'Campanus'
}

# Fixed times for NSE analysis - Now set to None by default
# Will be overridden by user inputs from GUI
MORNING_TIME = None
EVENING_TIME = None

# Default place for NSE (Mumbai)
DEFAULT_PLACE = "Mumbai"
DEFAULT_COORDS = (19.0760, 72.8777)

# Signs in order
SIGNS = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo',
         'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']

# Export settings
EXPORT_DIR = 'exports'  # Will be created automatically

# Default fallback times (only used if user provides no input)
DEFAULT_MORNING = "09:15"
DEFAULT_EVENING = "15:30"