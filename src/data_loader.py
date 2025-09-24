# utility-anomaly-detection-dashboard\src\data_loader.py

import pandas as pd
from pathlib import Path

def load_csv(path: str) -> pd.DataFrame:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"CSV not found: {path}")

    df = pd.read_csv(
        p,
        sep=";",
        na_values=["?", "NA", "nan"],
        low_memory=False
    )

    # Combine Date + Time
    if "Date" in df.columns and "Time" in df.columns:
        df["datetime"] = pd.to_datetime(
            df["Date"] + " " + df["Time"],
            format="%d/%m/%Y %H:%M:%S",
            errors="coerce",
            dayfirst=True
        )
        df.drop(columns=["Date", "Time"], inplace=True)
    else:
        raise ValueError(f"Expected 'Date' and 'Time' columns, but found: {df.columns.tolist()}")

    # Rename for consistency
    if "Global_active_power" in df.columns:
        df.rename(columns={"Global_active_power": "consumption_kwh"}, inplace=True)
    else:
        raise ValueError("Expected column 'Global_active_power' not found in dataset")

    # Convert numeric columns
    numeric_cols = [
        "consumption_kwh", "Global_reactive_power", "Voltage",
        "Global_intensity", "Sub_metering_1", "Sub_metering_2", "Sub_metering_3"
    ]
    df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric, errors="coerce")

    return df
