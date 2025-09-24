# utility-anomaly-detection-dashboard\src\anomaly_detection.py
import pandas as pd
import numpy as np

def z_score_anomalies(df: pd.DataFrame, value_col='consumption_kwh', window=None, threshold=3.0):
    df = df.copy()
    vals = df[value_col].astype(float)

    if window is None:
        mu = vals.mean()
        sigma = vals.std(ddof=0)
        sigma = sigma if sigma != 0 else 1e-9
        z = (vals - mu) / sigma
    else:
        rolling_mean = vals.rolling(window, min_periods=1).mean()
        rolling_std = vals.rolling(window, min_periods=1).std(ddof=0).replace(0, np.nan)
        z = (vals - rolling_mean) / rolling_std

    df['z_score'] = z
    df['is_anomaly_z'] = z.abs() > threshold
    df['anomaly_severity_z'] = z.abs()
    return df

def yoy_variance_anomalies(df: pd.DataFrame, value_col='consumption_kwh', pct_threshold=0.5):
    df = df.copy()
    if 'year' not in df.columns or 'month' not in df.columns:
        df['year'] = df['datetime'].dt.year
        df['month'] = df['datetime'].dt.month

    df = df.set_index('datetime')
    df['yoy_pct'] = df[value_col].pct_change(periods=12)
    df['is_anomaly_yoy'] = df['yoy_pct'].abs() > pct_threshold
    df = df.reset_index()
    return df

def combine_anomalies(df: pd.DataFrame):
    df = df.copy()
    df['is_anomaly'] = df[['is_anomaly_z', 'is_anomaly_yoy']].any(axis=1)
    df['severity_composite'] = df.apply(
        lambda row: max(
            row['anomaly_severity_z'] if pd.notnull(row['anomaly_severity_z']) else 0,
            abs(row['yoy_pct']) if pd.notnull(row['yoy_pct']) else 0
        ), axis=1
    )
    return df
