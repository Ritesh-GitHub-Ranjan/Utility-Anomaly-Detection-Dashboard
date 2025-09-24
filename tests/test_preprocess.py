import pandas as pd
from src.preprocess import clean_and_resample

def test_clean_resample_basic():
    data = {'date': ['2021-01-01', '2021-02-01', '2021-04-01'], 'consumption_kwh': [10, 12, 14]}
    df = pd.DataFrame(data)
    out = clean_and_resample(df)
    # After resampling monthly, Feb->Mar gap should be interpolated
    assert len(out) >= 4
    assert 'year' in out.columns and 'month' in out.columns
