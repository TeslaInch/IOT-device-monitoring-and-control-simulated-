# 🏠 Indoor Environmental Anomaly Detector

**Real-time simulated IoT monitoring system for indoor temperature, humidity, and air quality.**

---

## Overview
This project simulates a smart indoor environment monitoring system that detects anomalies in real-time. Using machine learning and time-series analysis, the system identifies unusual sensor readings and alerts users immediately.

Key features:
- Simulated sensor data for temperature (°C), humidity (%), and AQI.
- Automatic anomaly detection using **Isolation Forest**.
- Real-time dashboard with metrics, charts, and alerts via **Streamlit**.
- Adjustable time window to display recent data.

---

## How It Works
1. **Data Simulation:** Random sensor readings are generated every few seconds, including occasional anomalies (spikes/drops).  
2. **Anomaly Detection:** An Isolation Forest model trains on recent readings to identify unusual patterns.  
3. **Dashboard Display:** Latest readings are shown with metrics, a line chart for trends, and red alerts for detected anomalies.  
4. **Continuous Monitoring:** The dashboard refreshes automatically, updating readings and alerts in real-time.

---