import os
from dotenv import load_dotenv

load_dotenv()

# API Configuration
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "")
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

# Database Configuration
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./weather_data.db")

# Cities to track
CITIES = ["New York", "London", "Tokyo", "Delhi", "Sydney"]
