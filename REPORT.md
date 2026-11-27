# Delhi AQI Analysis – Project Report

## Abstract
This project analyzes 561 hourly pollutant observations spanning 1 January 2023 00:00 to 24 January 2023 08:00. It focuses on particulate matter and gaseous pollutants, using descriptive statistics, correlation analysis, daily aggregation, indicative CPCB-style sub-indices, and comparisons with NAAQS concentration limits.

## Dataset and scope
The supplied file contains date, CO, NO, NO2, O3, SO2, PM2.5, PM10 and NH3. The initial inspection found no missing values or duplicate rows. It contains no monitoring-station identifiers, coordinates, meteorological variables or Pb measurements.

## Methodology
1. Parse timestamps and pollutant columns.
2. Sort observations and average duplicate timestamps if present.
3. Treat negative concentrations as missing.
4. Aggregate daily pollutant means.
5. Calculate pollutant sub-indices using CPCB concentration breakpoints and linear interpolation.
6. Use daily means for 24-hour pollutants and maximum rolling 8-hour means for CO and O3.
7. Compare daily means with NAAQS limits and produce plots.

## Important caveat
Concentration units are not specified in the CSV. The analysis assumes µg/m³ for the pollutant columns and converts CO from µg/m³ to mg/m³. This must be verified with the data provider. AQI outputs are indicative, not official CPCB-reported AQI.

## Results
The supplied observations show high particulate concentrations. The mean hourly PM2.5 and PM10 values should be taken from `outputs/descriptive_statistics.csv` after running the reproducible pipeline. The strongest relationships are available in `outputs/correlation_matrix.csv`. The daily exceedance table is in `outputs/naaqs_exceedance_summary.csv`.

## Interpretation
This short January sample can describe hourly and daily variation within the observed period. It cannot establish year-round seasonal behavior or identify spatial hotspots. The absence of weather measurements also prevents attribution of pollution changes to wind, temperature, humidity or rainfall.

## Recommendations
Extend the dataset across multiple seasons and years; add station IDs and coordinates; join weather observations; verify units and provenance; and compare calculated AQI against official CPCB station bulletins for validation.\n