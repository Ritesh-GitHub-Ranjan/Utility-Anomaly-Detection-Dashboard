# utility-anomaly-detection-dashboard\src\pipeline.py

from pathlib import Path
from .data_loader import load_csv
from .preprocess import clean_and_resample
from .anomaly_detection import z_score_anomalies, yoy_variance_anomalies, combine_anomalies
from .visualize import plot_timeseries_with_anomalies

def run_pipeline(csv_path: str, output_dir: str = None):
    df = load_csv(csv_path)
    df_clean = clean_and_resample(df)

    df_z = z_score_anomalies(df_clean, threshold=3.0)
    df_yoy = yoy_variance_anomalies(df_z, pct_threshold=0.5)
    df_combined = combine_anomalies(df_yoy)

    anomalies_z = df_z[df_z["is_anomaly_z"]].copy()
    anomalies_combined = df_combined[df_combined["is_anomaly"]].copy()

    if output_dir:
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        df_combined.to_csv(Path(output_dir)/'anomaly_results.csv', index=False)
        anomalies_z.to_csv(Path(output_dir)/'zscore_anomalies.csv', index=False)
        anomalies_combined.to_csv(Path(output_dir)/'combined_anomalies.csv', index=False)

    plt = plot_timeseries_with_anomalies(df_combined, anomaly_col='is_anomaly')
    preview_path = Path(output_dir or '.')/'anomaly_preview.png'
    plt.savefig(preview_path, dpi=150)
    plt.close()

    return df_clean, anomalies_z, anomalies_combined
