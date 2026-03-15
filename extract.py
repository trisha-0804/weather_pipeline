import requests
import logging
from config import OPENWEATHER_API_KEY, BASE_URL
from typing import Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def extract_weather_data(city: str) -> Optional[dict]:
    """
    Fetches weather data for a specific city from OpenWeatherMap API.
    """
    if not OPENWEATHER_API_KEY or OPENWEATHER_API_KEY == "your_openweather_api_key_here":
        logger.warning(f"API key missing. Generating realistic mock data for {city}.")
        import random
        return {
            "name": city,
            "main": {
                "temp": float(f"{random.uniform(5.0, 35.0):.2f}"),
                "humidity": random.randint(30, 95),
                "pressure": random.randint(990, 1025)
            },
            "wind": {
                "speed": float(f"{random.uniform(0.0, 15.0):.2f}")
            }
        }

    params = {
        "q": city,
        "appid": OPENWEATHER_API_KEY,
        "units": "metric"  # Temperature in Celsius
    }
    
    try:
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as e:
        logger.error(f"HTTP Error for {city}: {e}")
        return None
    except Exception as e:
        logger.error(f"Error fetching data for {city}: {e}")
        return None
