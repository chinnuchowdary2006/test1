import streamlit as st
import random
import time
import pandas as pd
from model import get_trained_model
from database import insert_sensor_data, get_all_data

st.set_page_config(page_title="AI Edge-Cloud Monitoring", layout="wide")
st.title("AI Edge-Cloud Monitoring")

model = get_trained_model()

temp = random.uniform(22, 32)
humidity = random.uniform(40, 60)
vibration = random.uniform(0, 2)

prediction, confidence = model.predict(temp, humidity, vibration)
status = "NORMAL" if prediction == 1 else "ANOMALY"

col1, col2, col3 = st.columns(3)
col1.metric("Temperature", f"{temp:.2f} °C")
col2.metric("Humidity", f"{humidity:.2f} %")
col3.metric("Vibration", f"{vibration:.2f}")

if status == "NORMAL":
    st.success(f"✅ System Normal | {status} | Confidence: {confidence:.2f}")
else:
    st.error(f"⚠️ Anomaly Detected | {status} | Confidence: {confidence:.2f}")

try:
    insert_sensor_data(temp, humidity, vibration, status)
    data = get_all_data(10)
    if data:
        df = pd.DataFrame(data, columns=["ID", "Temperature", "Humidity", "Vibration", "Status", "Time"])
        st.subheader("Recent Sensor Data")
        st.dataframe(df)
except Exception as e:
    st.warning(f"Database note: {e}")

time.sleep(2)
st.rerun()