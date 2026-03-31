import pandas as pd

def compute_metrics(df):
    total_trips = len(df)
    total_fare = df["fare"].sum()
    top_location = df["location"].mode()[0]

    df["hour"] = pd.to_datetime(df["timestamp"]).dt.hour
    peak_hour = df["hour"].mode()[0]

    return {
        "total_trips": total_trips,
        "total_fare": total_fare,
        "top_location": top_location,
        "peak_hour": peak_hour
    }