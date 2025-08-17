# generate_data.py

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

# Ensure folder exists
os.makedirs("data", exist_ok=True)

# Simulate 300 readings at 1-min intervals
timestamps = pd.date_range(start=datetime.now() - timedelta(minutes=300), periods=300, freq='1min')
data = {
    "timestamp": timestamps,
    "temp": np.random.normal(loc=24, scale=1, size=300).round(2),
    "humidity": np.random.normal(loc=50, scale=5, size=300).round(2),
    "aqi": np.random.normal(loc=40, scale=3, size=300).round(2)
}

df = pd.DataFrame(data)
df.to_csv("data/sensor_data.csv", index=False)
print("✅ Sensor data generated.")