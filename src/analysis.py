"""Statistical summaries and benchmark exceedance calculations."""
import pandas as pd
import numpy as np
from scipy.stats import pearsonr, spearmanr

# NAAQS limits. Daily limits are compared with daily means.
NAAQS_24H = {
    "pm2_5": 60, "pm10": 100, "no2": 80, "so2": 80, "nh3": 400
}

def descriptive_statistics(df):
    return df.select_dtypes(include="number").describe().T

def correlation_matrix(df):
    return df.select_dtypes(include="number").corr(method="pearson")

def exceedance_summary(daily):
    rows = []
    for pollutant, limit in NAAQS_24H.items():
        values = daily[pollutant].dropna()
        n = len(values)
        exceed = int((values > limit).sum())
        rows.append({
            "pollutant": pollutant, "24h_standard_ug_m3": limit,
            "valid_days": n, "exceedance_days": exceed,
            "exceedance_percent": round(100 * exceed / n, 2) if n else np.nan
        })
    return pd.DataFrame(rows)

def correlation_with_pvalues(df):
    cols = df.select_dtypes(include="number").columns
    corr = df[cols].corr()
    pvals = pd.DataFrame(np.nan, index=cols, columns=cols)
    for a in cols:
        for b in cols:
            pair = df[[a,b]].dropna()
            if a == b and len(pair) >= 2:
                pvals.loc[a,b] = 0.0
            elif len(pair) >= 3 and pair[a].nunique() > 1 and pair[b].nunique() > 1:
                pvals.loc[a,b] = pearsonr(pair[a], pair[b]).pvalue
    return corr, pvals
