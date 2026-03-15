from sqlalchemy import Column, Integer, String, Float, DateTime
from database import Base
import datetime

class WeatherData(Base):
    __tablename__ = "weather_data"

    id = Column(Integer, primary_key=True, index=True)
    city = Column(String(50), index=True)
    temperature = Column(Float)
    humidity = Column(Float)
    wind_speed = Column(Float)
    pressure = Column(Float)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
