# utility-anomaly-detection-dashboard\src\visualize.py

import matplotlib.pyplot as plt

def plot_timeseries_with_anomalies(df, value_col='consumption_kwh', anomaly_col='is_anomaly'):
    """
    Plot a time series with anomalies highlighted.
    
    Returns the matplotlib object for saving/preview.
    """
    plt.figure(figsize=(14,5))
    
    plt.plot(df['datetime'], df[value_col], label=value_col, alpha=0.6)

    if anomaly_col in df.columns:
        anomalies = df[df[anomaly_col]]
        plt.scatter(
            anomalies['datetime'],
            anomalies[value_col],
            color='red', label='Anomalies', s=30, zorder=5
        )

    plt.title(f"{value_col} with Anomalies Highlighted")
    plt.xlabel("Time")
    plt.ylabel(value_col)
    plt.legend()
    plt.tight_layout()
    
    return plt
