"""Data loading, validation, cleaning, and aggregation."""
from pathlib import Path
import pandas as pd
import numpy as np

DATE_COL = "date"
POLLUTANTS = ["co", "no", "no2", "o3", "so2", "pm2_5", "pm10", "nh3"]

def load_and_clean(path):
    df = pd.read_csv(path)
    required = [DATE_COL] + POLLUTANTS
    missing_cols = [c for c in required if c not in df.columns]
    if missing_cols:
        raise ValueError(f"Dataset is missing required columns: {missing_cols}")

    df = df[required].copy()
    df[DATE_COL] = pd.to_datetime(df[DATE_COL], errors="coerce")
    for col in POLLUTANTS:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=[DATE_COL])
    df = df.sort_values(DATE_COL)
    # Resolve duplicate timestamps by averaging their numeric measurements.
    df = df.groupby(DATE_COL, as_index=False)[POLLUTANTS].mean()
    # Negative concentrations are physically invalid; convert them to missing.
    df[POLLUTANTS] = df[POLLUTANTS].mask(df[POLLUTANTS] < 0)
    return df

def daily_aggregates(df):
    indexed = df.set_index(DATE_COL).sort_index()
    daily = indexed.resample("D").agg(["mean", "count"])
    means = indexed.resample("D").mean(numeric_only=True)
    counts = indexed.resample("D").count()
    means["valid_hour_count"] = counts[POLLUTANTS].max(axis=1)
    means["pm2_5_hour_count"] = counts["pm2_5"]
    means["pm10_hour_count"] = counts["pm10"]
    means["is_full_day_for_24h"] = counts["pm2_5"].ge(16) & counts["pm10"].ge(16)
    return means

def add_season(date_series):
    month = date_series.dt.month
    return np.select(
        [month.isin([12, 1, 2]), month.isin([3, 4, 5]),
         month.isin([6, 7, 8, 9]), month.isin([10, 11])],
        ["Winter", "Summer", "Monsoon", "Post-monsoon"],
        default="Unknown"
    )
