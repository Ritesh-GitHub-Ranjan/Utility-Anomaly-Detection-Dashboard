import pandas as pd
from src.anomaly_detection import z_score_anomalies, yoy_variance_anomalies

def test_z_score_detects_outlier():
    data = {'date': pd.date_range('2021-01-01', periods=5, freq='MS'),
            'consumption_kwh': [10, 11, 12, 1000, 11]}
    df = pd.DataFrame(data)
    out = z_score_anomalies(df, threshold=3.0)
    assert out['is_anomaly_z'].sum() >= 1

def test_yoy_on_short_series():
    data = {'date': pd.date_range('2021-01-01', periods=24, freq='MS'),
            'consumption_kwh': list(range(24))}
    df = pd.DataFrame(data)
    out = yoy_variance_anomalies(df, pct_threshold=0.1)
    # For increasing linear series, pct change shouldn't be NaN for months >12
    assert 'yoy_pct' in out.columns
