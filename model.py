# model.py
import pandas as pd
from sklearn.ensemble import IsolationForest

def train_model(data: pd.DataFrame):
    model = IsolationForest(contamination=0.03)
    model.fit(data[['temp', 'humidity', 'aqi']])
    return model

def detect_anomalies(model, data: pd.DataFrame):
    data = data.copy()  # 🔒 Safe copy to prevent SettingWithCopyWarning
    preds = model.predict(data[['temp', 'humidity', 'aqi']])
    data['anomaly'] = [1 if p == -1 else 0 for p in preds]
    return data

