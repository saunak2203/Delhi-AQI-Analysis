"""Indicative CPCB-style AQI sub-index calculation.

IMPORTANT:
- Concentration breakpoints are based on India's CPCB National AQI.
- PM2.5, PM10, NO2, SO2 and NH3 use 24-hour concentrations.
- CO and O3 use the maximum valid rolling 8-hour mean in each day.
- The supplied CSV has no unit metadata. This project assumes gas and
  particulate concentrations are in µg/m3, and converts CO to mg/m3.
- The dataset lacks Pb, so the result is based only on available pollutants.
- Treat results as indicative until source units and averaging conventions
  are confirmed against the original data provider.
"""
import numpy as np
import pandas as pd

# Each tuple: (concentration lower, concentration upper, AQI lower, AQI upper)
# CO breakpoints are in mg/m3; all other pollutants are in µg/m3.
BREAKPOINTS = {
    "pm2_5": [(0,30,0,50),(30,60,50,100),(60,90,100,200),
              (90,120,200,300),(120,250,300,400),(250,500,400,500)],
    "pm10": [(0,50,0,50),(50,100,50,100),(100,250,100,200),
             (250,350,200,300),(350,430,300,400),(430,600,400,500)],
    "no2": [(0,40,0,50),(40,80,50,100),(80,180,100,200),
            (180,280,200,300),(280,400,300,400),(400,1000,400,500)],
    "so2": [(0,40,0,50),(40,80,50,100),(80,380,100,200),
            (380,800,200,300),(800,1600,300,400),(1600,2000,400,500)],
    "nh3": [(0,200,0,50),(200,400,50,100),(400,800,100,200),
            (800,1200,200,300),(1200,1800,300,400),(1800,2400,400,500)],
    "o3": [(0,50,0,50),(50,100,50,100),(100,168,100,200),
           (168,208,200,300),(208,748,300,400),(748,1000,400,500)],
    "co": [(0,1,0,50),(1,2,50,100),(2,10,100,200),
           (10,17,200,300),(17,34,300,400),(34,50,400,500)]
}

def sub_index(concentration, pollutant):
    if pd.isna(concentration) or concentration < 0:
        return np.nan
    for c_lo, c_hi, i_lo, i_hi in BREAKPOINTS[pollutant]:
        if c_lo <= concentration <= c_hi:
            return round((i_hi-i_lo)/(c_hi-c_lo)*(concentration-c_lo)+i_lo)
    if concentration > BREAKPOINTS[pollutant][-1][1]:
        return 500
    return np.nan

def daily_aqi(hourly_df, min_hours=16, co_input_unit="ug/m3"):
    """Return daily pollutant concentrations, sub-indices and indicative AQI."""
    df = hourly_df.copy()
    df["date"] = pd.to_datetime(df["date"])
    df = df.set_index("date").sort_index()
    rows = []
    for day, group in df.groupby(df.index.date):
        row = {"date": pd.Timestamp(day)}
        # 24-hour pollutants: require at least 16 valid hourly observations.
        for p in ["pm2_5", "pm10", "no2", "so2", "nh3"]:
            vals = group[p].dropna()
            row[p] = vals.mean() if len(vals) >= min_hours else np.nan
        # 8-hour pollutants: use the highest rolling 8-hour average.
        for p in ["co", "o3"]:
            series = group[p].sort_index()
            rolling = series.rolling("8h", min_periods=8).mean()
            row[p] = rolling.max() if rolling.notna().any() else np.nan
        # Convert CO from µg/m3 to mg/m3 when configured.
        if co_input_unit == "ug/m3" and pd.notna(row["co"]):
            row["co"] = row["co"] / 1000.0

        for p in BREAKPOINTS:
            row[f"{p}_subindex"] = sub_index(row[p], p)

        sub_cols = [f"{p}_subindex" for p in BREAKPOINTS]
        valid = [c for c in sub_cols if pd.notna(row[c])]
        pm_valid = any(pd.notna(row[f"{p}_subindex"]) for p in ["pm2_5", "pm10"])
        row["valid_subindex_count"] = len(valid)
        row["aqi"] = max([row[c] for c in valid]) if len(valid) >= 3 and pm_valid else np.nan
        row["dominant_pollutant"] = (
            max(valid, key=lambda c: row[c]).replace("_subindex", "")
            if pd.notna(row["aqi"]) else None
        )
        rows.append(row)
    result = pd.DataFrame(rows)
    result["aqi_category"] = result["aqi"].apply(aqi_category)
    return result

def aqi_category(value):
    if pd.isna(value): return "Insufficient data"
    if value <= 50: return "Good"
    if value <= 100: return "Satisfactory"
    if value <= 200: return "Moderate"
    if value <= 300: return "Poor"
    if value <= 400: return "Very Poor"
    return "Severe"
