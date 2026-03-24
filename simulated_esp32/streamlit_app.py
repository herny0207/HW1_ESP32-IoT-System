import streamlit as st
import sqlite3
import pandas as pd
import time

DB_FILE = "aiotdb.db"

st.set_page_config(page_title="AIoT Dashboard", layout="wide")
st.title("AIoT Sensor Data Dashboard")

def load_data():
    try:
        conn = sqlite3.connect(DB_FILE)
        query = "SELECT * FROM sensors ORDER BY timestamp DESC LIMIT 100"
        df = pd.read_sql_query(query, conn)
        conn.close()
        return df
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return pd.DataFrame()

placeholder = st.empty()

while True:
    df = load_data()
    with placeholder.container():
        if not df.empty:
            latest = df.iloc[0]
            
            # KPIs
            col1, col2, col3 = st.columns(3)
            col1.metric("Latest Temperature (°C)", f"{latest['temperature']} °C")
            col2.metric("Latest Humidity (%)", f"{latest['humidity']} %")
            col3.metric("WiFi RSSI (dBm)", f"{latest['wifi_rssi']} dBm")
            
            # Charts
            st.subheader("Temperature Trend")
            df_chart = df[['timestamp', 'temperature']].copy()
            df_chart['timestamp'] = pd.to_datetime(df_chart['timestamp'])
            st.line_chart(df_chart.set_index('timestamp'))
            
            st.subheader("Humidity Trend")
            df_chart_hum = df[['timestamp', 'humidity']].copy()
            df_chart_hum['timestamp'] = pd.to_datetime(df_chart_hum['timestamp'])
            st.line_chart(df_chart_hum.set_index('timestamp'))
            
            # Data Table
            st.subheader("Recent Data (Table)")
            st.dataframe(df.head(20))
        else:
            st.warning("No data available yet.")
            
    time.sleep(2)
