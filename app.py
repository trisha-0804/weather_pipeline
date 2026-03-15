import streamlit as st
import pandas as pd
from database import engine
from sqlalchemy import text
import datetime

st.set_page_config(page_title="Weather Data Dashboard", layout="wide", page_icon="🌤️")

# Custom CSS for modern design aesthetics
st.markdown("""
<style>
    /* Main container background */
    .stApp {
        background-color: #0e1117;
        color: #fafafa;
    }
    
    /* Metrics container styling */
    div[data-testid="metric-container"] {
        background-color: #1e2129;
        border-radius: 12px;
        padding: 20px;
        border: 1px solid #363b45;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    div[data-testid="metric-container"]:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
    }
    
    /* Title styling */
    h1, h2, h3 {
        color: #4da6ff !important;
        font-family: 'Inter', sans-serif;
    }
    
    /* Charts background styling */
    .css-1v0mbdj {
        background-color: #1e2129;
        border-radius: 12px;
        padding: 15px;
    }
</style>
""", unsafe_allow_html=True)

st.title("🌤️ Weather Data Pipeline Dashboard")
st.markdown("Monitor real-time and historical weather trends across global cities, powered by our automated Python ETL pipeline and MySQL Data Warehouse.")

@st.cache_data(ttl=60)
def load_data():
    """
    Fetch data from database using Pandas.
    """
    try:
        # We query the table ensuring it exists, handling errors if it doesn't
        query = "SELECT * FROM weather_data"
        df = pd.read_sql(query, con=engine)
        return df
    except Exception as e:
        st.error(f"Error connecting to database (or table not found): {e}")
        return pd.DataFrame()

df = load_data()

if df.empty:
    st.warning("⚠️ No data found in the database. Please ensure the ETL pipeline has been run. Check your `.env` configuration and run `python etl_pipeline.py`.")
else:
    # Convert timestamp to datetime if not already
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    # Overview metrics
    st.header("🌍 Latest Weather Metrics")
    latest_data = df.sort_values('timestamp').groupby('city').last().reset_index()
    
    cols = st.columns(len(latest_data) if len(latest_data) > 0 else 1)
    
    for idx, row in latest_data.iterrows():
        with cols[idx]:
            # Simple logic to determine if temperature is hot or cold for indicator color
            temp_delta_color = "normal"
            if row['temperature'] > 30:
                temp_delta_color = "inverse" # Hot
                delta_str = f"🌡️ Hot / Hum: {row['humidity']}%"
            elif row['temperature'] < 10:
                temp_delta_color = "off" # Cold
                delta_str = f"❄️ Cold / Hum: {row['humidity']}%"
            else:
                delta_str = f"☁️ Mild / Hum: {row['humidity']}%"
                
            st.metric(
                label=f"**{row['city']}**", 
                value=f"{row['temperature']} °C", 
                delta=delta_str,
                delta_color=temp_delta_color
            )
            
    st.divider()
    
    # Visualizations
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📈 Temperature Trends Over Time")
        # Ensure data is sorted by timestamp for line chart
        df_sorted = df.sort_values('timestamp')
        st.line_chart(
            data=df_sorted,
            x='timestamp',
            y='temperature',
            color='city',
            use_container_width=True
        )
        
        st.subheader("💨 Wind Speed Analytics")
        st.bar_chart(
            data=df_sorted,
            x='timestamp',
            y='wind_speed',
            color='city',
            use_container_width=True
        )

    with col2:
        st.subheader("💧 Humidity Variations")
        st.line_chart(
            data=df_sorted,
            x='timestamp',
            y='humidity',
            color='city',
            use_container_width=True
        )
        
        st.subheader("📋 Historical Weather Data")
        # Display latest records first
        st.dataframe(
            df.sort_values('timestamp', ascending=False).head(50), 
            use_container_width=True,
            hide_index=True
        )

# Sidebar mapping info or filters
st.sidebar.title("Configuration")
st.sidebar.info("This is a data pipeline demo. It extracts data from the OpenWeatherMap API, cleans it, inserts it into a relational database, and visualizes it here.")
st.sidebar.caption("Last Dashboard Update: " + datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
