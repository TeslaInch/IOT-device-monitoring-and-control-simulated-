
# app.py

# app.py

import streamlit as st
import pandas as pd
import numpy as np
import time
from model import train_model, detect_anomalies

st.set_page_config(page_title="🏠 Indoor Anomaly Detector", layout="centered")
st.title("🏠 Indoor Environmental Anomaly Detector")
st.markdown("Real-time simulated IoT monitoring of temperature, humidity, and AQI.")

# Session state to store simulated data
if "data" not in st.session_state:
    st.session_state.data = pd.DataFrame(columns=["timestamp", "temp", "humidity", "aqi"])

# Simulate new sensor data
def generate_sensor_data():
    ts = pd.Timestamp.now()

    # Normal values
    temp = np.random.normal(25, 2)         # ~25°C ± 2
    humidity = np.random.normal(50, 10)    # ~50% ± 10
    aqi = np.random.normal(80, 15)         # ~80 ± 15

    # Inject anomalies occasionally
    if np.random.rand() < 0.15:  # 15% chance anomaly
        temp += np.random.choice([10, -10])   # spike/drop
        humidity += np.random.choice([30, -30])
        aqi += np.random.choice([100, 200])   # pollution spike

    return {"timestamp": ts, "temp": temp, "humidity": humidity, "aqi": aqi}

# Generate new reading every refresh
new_row = generate_sensor_data()
st.session_state.data = pd.concat(
    [st.session_state.data, pd.DataFrame([new_row])],
    ignore_index=True
)

# Keep last 100 readings
df = st.session_state.data.tail(100)

# Train model on current data
model = train_model(df)
df = detect_anomalies(model, df)

# Current reading
latest = df.iloc[-1]
st.metric("🌡️ Temperature (°C)", f"{latest['temp']:.2f}")
st.metric("💧 Humidity (%)", f"{latest['humidity']:.2f}")
st.metric("🧪 AQI", f"{latest['aqi']:.2f}")

# Alert if anomaly
if latest["anomaly"] == 1:
    st.error("🚨 **CRITICAL ENVIRONMENTAL ANOMALY DETECTED!**")
    st.markdown(f"""
    **Details:**
    - 🌡️ Temp: `{latest['temp']:.2f} °C`
    - 💧 Humidity: `{latest['humidity']:.2f} %`
    - 🧪 AQI: `{latest['aqi']:.2f}`
    """)

# Chart
st.line_chart(df.set_index("timestamp")[["temp", "humidity", "aqi"]])

# Auto-refresh every 5 seconds
time.sleep(5)
st.rerun()

