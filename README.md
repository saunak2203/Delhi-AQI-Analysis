# Delhi Air Quality Index (AQI) Analysis

## About the Project

This project focuses on analyzing air pollution in Delhi using Python and data analysis techniques. The aim is to understand how different pollutants affect air quality, identify pollution patterns, and compare the observed pollutant levels with established air quality standards.

The analysis uses hourly air quality measurements and includes data preprocessing, statistical analysis, AQI calculation, and graphical representations of pollution trends.

## Dataset

The dataset contains hourly measurements of the following pollutants:

- PM2.5
- PM10
- Carbon Monoxide (CO)
- Nitrogen Monoxide (NO)
- Nitrogen Dioxide (NO2)
- Ozone (O3)
- Sulphur Dioxide (SO2)
- Ammonia (NH3)

The supplied dataset contains 561 observations covering January 1–24, 2023.

## Technologies Used

- Python
- Pandas and NumPy
- Matplotlib
- Seaborn
- SciPy
- Git and GitHub

## Project Structure

```text
Delhi-AQI-Analysis/
│
├── data/
│   ├── raw/
│   │   └── delhiaqi.csv
│   └── processed/
│
├── outputs/
│   ├── figures/
│   └── statistical_results/
│
├── src/
│   ├── data_processing.py
│   ├── aqi_calculation.py
│   ├── analysis.py
│   └── visualizations.py
│
├── tests/
├── run_analysis.py
├── requirements.txt
├── REPORT.md
└── README.md
```

## Analysis Performed

The project covers the following steps:

1. **Data Cleaning:** Loading the CSV dataset, handling timestamps, checking missing values, and preparing pollutant measurements for analysis.

2. **Statistical Analysis:** Calculating descriptive statistics and examining relationships between different pollutants using correlation analysis.

3. **AQI Calculation:** Calculating pollutant sub-indices using CPCB-based concentration breakpoints and comparing the results with air quality categories.

4. **Standard Comparison:** Comparing daily pollutant concentrations with the National Ambient Air Quality Standards (NAAQS).

5. **Data Visualization:** Creating graphs to understand daily pollution trends, hourly variations, pollutant distributions, and correlations.

## How to Run the Project

**1. Clone the repository**

```bash
git clone https://github.com/YOUR-USERNAME/Delhi-AQI-Analysis.git
```

**2. Open the project directory**

```bash
cd Delhi-AQI-Analysis
```

**3. Install the required libraries**

```bash
pip install -r requirements.txt
```

**4. Run the analysis**

```bash
python run_analysis.py
```

The analysis results, processed datasets, and visualizations will be generated in their respective folders.

## Key Observations and Limitations

The analysis helps identify particulate pollution patterns and relationships between different pollutants during the observed period.

However, the available dataset covers only January 2023 and does not contain monitoring-station locations or weather information. Therefore, a complete seasonal comparison or geographical pollution analysis would require additional data.

The AQI results are indicative calculations. The original dataset's measurement units should be verified before treating them as official AQI values.

## Future Scope

- Extend the analysis to cover multiple seasons and years.
- Include geographical data to identify pollution hotspots.
- Study the relationship between weather conditions and air pollution.
- Explore machine learning techniques for AQI prediction.

## References

- Central Pollution Control Board (CPCB): https://cpcb.nic.in/
- National Ambient Air Quality Standards (NAAQS): https://cpcb.nic.in/air-quality-standard/
- OpenAQ: https://openaq.org/