import pandas as pd
import logging
from database import engine
from models import WeatherData

logger = logging.getLogger(__name__)

def load_weather_data(df: pd.DataFrame):
    """
    Loads transformed Pandas DataFrame into database.
    """
    if df.empty:
        logger.info("Dataframe is empty, skipping load.")
        return
        
    try:
        # Append data to the DB using SQLAlchemy engine and pandas to_sql
        df.to_sql(name=WeatherData.__tablename__, con=engine, if_exists='append', index=False)
        logger.info(f"Successfully loaded data for {df['city'].iloc[0]}")
    except Exception as e:
        logger.error(f"Error loading to database: {e}")
