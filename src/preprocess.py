# utility-anomaly-detection-dashboard\src\preprocess.py

import pandas as pd

def clean_and_resample(df: pd.DataFrame, freq='D') -> pd.DataFrame:
    """
    Clean the dataframe and resample to the specified frequency.
    
    - Ensures 'datetime' column exists
    - Fills missing values forward/backward
    - Resamples numeric columns
    """
    df = df.copy()

    if 'datetime' not in df.columns:
        raise ValueError("DataFrame must contain a 'datetime' column")

    df['datetime'] = pd.to_datetime(df['datetime'])
    df = df.set_index('datetime').sort_index()

    # Fill missing values
    df = df.ffill().bfill()

    # Resample numeric columns
    numeric_cols = df.select_dtypes(include='number').columns
    df_resampled = df[numeric_cols].resample(freq).mean()
    df_resampled = df_resampled.reset_index()
    return df_resampled
