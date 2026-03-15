import logging
import time
from config import CITIES
from database import engine, Base
from extract import extract_weather_data
from transform import transform_weather_data
from load import load_weather_data

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def run_etl():
    """
    Runs the complete ETL pipeline for all configured cities.
    """
    logger.info("Starting ETL Pipeline run...")
    
    # Initialize database tables
    Base.metadata.create_all(bind=engine)
    
    for city in CITIES:
        logger.info(f"Processing city: {city}")
        
        # 1. Extract
        raw_data = extract_weather_data(city)
        if not raw_data:
            continue
            
        # 2. Transform
        processed_df = transform_weather_data(raw_data)
        
        # 3. Load
        if not processed_df.empty:
            load_weather_data(processed_df)
            
    logger.info("ETL Pipeline run completed.")

if __name__ == "__main__":
    # For demonstration purposes, we run the ETL pipeline once here.
    # In production, you would schedule this using time.sleep() in a loop, cron, or Airflow.
    run_etl()
