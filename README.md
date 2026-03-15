# Weather Data Engineering Pipeline

## Project Overview
This project represents a complete End-to-End Data Engineering ETL (Extract, Transform, Load) Pipeline. It collects real-time weather data from the public OpenWeatherMap API, cleans and processes the data using Pandas, stores the structured data in a MySQL database, and visualizes insights using a modern Streamlit Dashboard.

This is based on the PRD specification for the **Weather Data Pipeline** project.

## Architecture

1. **Extract**: Fetch data from OpenWeatherMap API using Python `requests`.
2. **Transform**: Clean and format JSON data into tabular format using `pandas` (checking for null values or malformed data).
3. **Load**: Write the clean data to a MySQL database using `SQLAlchemy`.
4. **Visualize**: Read the processed data from MySQL into a `streamlit` dashboard to display trends.

## Directory Structure
- `config.py`: Centralized configuration.
- `database.py`: SQLAlchemy database context and connection management.
- `models.py`: Database schema definition using SQLAlchemy ORM.
- `extract.py`: Module for interacting with the external OpenWeather API.
- `transform.py`: Module for data cleaning.
- `load.py`: Module for loading data into the database.
- `etl_pipeline.py`: The orchestrator script to run the pipeline end-to-end.
- `app.py`: Streamlit Dashboard for visualizing weather trends.

## Setup Instructions

### 1. Prerequisites
- Python 3.8 or higher.
- MySQL Server (Local or remote). If MySQL is not available, the default config uses an SQLite file `weather_data.db` as a fallback.
- An API Key from [OpenWeatherMap](https://openweathermap.org/api) (Free Tier).

### 2. Installation
```bash
# Create a virtual environment (optional but recommended)
python -m venv venv
venv\Scripts\activate   # On Windows

# Install required Python packages
pip install -r requirements.txt
```

### 3. Configuration
The application reads configuration from the `.env` file. Open `.env` and fill it with your credentials:

```dotenv
OPENWEATHER_API_KEY=your_openweather_api_key_here
# Replace with your MySQL connection string, e.g.: mysql+pymysql://root:password@localhost/weather_db
# Or use sqlite:///./weather_data.db
DATABASE_URL=mysql+pymysql://root:password@localhost/weather_db
```

### 4. Running the Pipeline
Run the ETL pipeline to fetch, process, and load the new data into the database:
```bash
python etl_pipeline.py
```
*(This can be scheduled using tools like `cron`, Windows Task Scheduler, or Apache Airflow for periodic execution).*

### 5. Launch the Dashboard
Run the Streamlit app to view the collected weather data:
```bash
streamlit run app.py
```
This will open a browser window displaying the charts and metrics.
