import streamlit as st
import pandas as pd
import glob
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from analytics.transportation_analytics import compute_metrics
from alerts.transportation_alert import generate_alerts

st.title("🚗 Smart Transportation Dashboard")

files = glob.glob("data/serving/transportation/*.parquet")

if files:
    df = pd.concat([pd.read_parquet(f) for f in files])

    metrics = compute_metrics(df)
    alerts = generate_alerts(metrics)

    st.metric("Total Trips", metrics["total_trips"])
    st.metric("Total Fare", metrics["total_fare"])
    st.metric("Top Location", metrics["top_location"])
    st.metric("Peak Hour", metrics["peak_hour"])

    st.subheader("🚨 Alerts")
    for alert in alerts:
        st.warning(alert)

    st.bar_chart(df["location"].value_counts())

    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df.set_index("timestamp", inplace=True)
    st.line_chart(df.resample("1min").size())

    st.dataframe(df.tail(10))

else:
    st.write("No data available...")