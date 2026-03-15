import pandas as pd
import datetime
import logging

from typing import Optional

logger = logging.getLogger(__name__)

def transform_weather_data(raw_data: Optional[dict]) -> pd.DataFrame:
    """
    Transforms and cleans raw JSON data from API into a structured Pandas DataFrame.
    """
    if not raw_data:
        return pd.DataFrame()

    try:
        extracted = {
            "city": raw_data.get("name"),
            "temperature": raw_data.get("main", {}).get("temp"),
            "humidity": raw_data.get("main", {}).get("humidity"),
            "wind_speed": raw_data.get("wind", {}).get("speed"),
            "pressure": raw_data.get("main", {}).get("pressure"),
            "timestamp": datetime.datetime.utcnow()
        }

        df = pd.DataFrame([extracted])
        
        # Basic cleaning: drop if any critical field is null
        df = df.dropna(subset=["city", "temperature", "humidity"])
        
        return df
    except Exception as e:
        logger.error(f"Error transforming data: {e}")
        return pd.DataFrame()
