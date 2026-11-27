"""Generate publication-friendly plots."""
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

def make_plots(hourly, daily, output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")

    # Daily particulate trends and NAAQS limits
    fig, ax = plt.subplots(figsize=(12,5))
    ax.plot(daily.index, daily["pm2_5"], marker="o", label="PM2.5")
    ax.plot(daily.index, daily["pm10"], marker="o", label="PM10")
    ax.axhline(60, linestyle="--", label="PM2.5 24-hour NAAQS (60)")
    ax.axhline(100, linestyle=":", label="PM10 24-hour NAAQS (100)")
    ax.set(title="Daily mean particulate matter", xlabel="Date", ylabel="Concentration (µg/m³)")
    ax.legend()
    fig.tight_layout()
    fig.savefig(output_dir/"daily_pm_trend.png", dpi=180)
    plt.close(fig)

    # Hour of day profile
    by_hour = hourly.groupby(hourly.index.hour)[["pm2_5","pm10"]].mean()
    fig, ax = plt.subplots(figsize=(10,5))
    by_hour.plot(ax=ax, marker="o")
    ax.set(title="Average particulate concentration by hour", xlabel="Hour of day", ylabel="Concentration (µg/m³)")
    ax.set_xticks(range(24))
    fig.tight_layout()
    fig.savefig(output_dir/"hourly_pollution_profile.png", dpi=180)
    plt.close(fig)

    # Correlation heatmap
    corr = hourly.select_dtypes(include="number").corr()
    fig, ax = plt.subplots(figsize=(9,7))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0, ax=ax)
    ax.set_title("Pollutant correlation matrix")
    fig.tight_layout()
    fig.savefig(output_dir/"pollutant_correlation_heatmap.png", dpi=180)
    plt.close(fig)

    # AQI trend
    if "aqi" in daily.columns:
        fig, ax = plt.subplots(figsize=(12,5))
        ax.plot(daily.index, daily["aqi"], marker="o")
        ax.set(title="Indicative daily AQI", xlabel="Date", ylabel="AQI")
        ax.set_ylim(bottom=0)
        fig.tight_layout()
        fig.savefig(output_dir/"daily_aqi_trend.png", dpi=180)
        plt.close(fig)

    # Distribution boxplot
    fig, ax = plt.subplots(figsize=(10,5))
    hourly[["pm2_5","pm10","no2","so2","o3","nh3"]].boxplot(ax=ax, showfliers=True)
    ax.set(title="Distribution of pollutant concentrations", ylabel="Concentration (dataset units)")
    ax.tick_params(axis="x", rotation=30)
    fig.tight_layout()
    fig.savefig(output_dir/"pollutant_boxplots.png", dpi=180)
    plt.close(fig)
