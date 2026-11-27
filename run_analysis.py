"""Run the complete Delhi AQI analysis pipeline from the repository root."""
from pathlib import Path
import sys
import pandas as pd

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from src.data_processing import load_and_clean, daily_aggregates
from src.aqi_calculation import daily_aqi
from src.analysis import descriptive_statistics, correlation_matrix, exceedance_summary
from src.visualizations import make_plots

RAW = ROOT/"data"/"raw"/"delhiaqi.csv"
PROCESSED = ROOT/"data"/"processed"
OUTPUTS = ROOT/"outputs"
FIGURES = OUTPUTS/"figures"
PROCESSED.mkdir(parents=True, exist_ok=True)
OUTPUTS.mkdir(parents=True, exist_ok=True)

def main():
    hourly = load_and_clean(RAW)
    daily_pollutants = daily_aggregates(hourly).reset_index()
    aqi = daily_aqi(hourly, min_hours=16, co_input_unit="ug/m3")
    daily = daily_pollutants.merge(aqi, on="date", how="left", suffixes=("", "_aqi"))

    hourly.to_csv(PROCESSED/"cleaned_hourly_data.csv", index=False)
    daily.to_csv(PROCESSED/"daily_analysis_with_aqi.csv", index=False)
    descriptive_statistics(hourly).to_csv(OUTPUTS/"descriptive_statistics.csv")
    correlation_matrix(hourly).to_csv(OUTPUTS/"correlation_matrix.csv")
    exceedance_summary(daily_pollutants.set_index("date")).to_csv(OUTPUTS/"naaqs_exceedance_summary.csv", index=False)
    make_plots(hourly.set_index("date"), daily.set_index("date"), FIGURES)

    print(f"Rows after cleaning: {len(hourly)}")
    print(f"Date range: {hourly.date.min()} to {hourly.date.max()}")
    print(f"Outputs saved under: {OUTPUTS}")

if __name__ == "__main__":
    main()
