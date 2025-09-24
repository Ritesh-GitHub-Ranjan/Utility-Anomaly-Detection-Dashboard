import os
from pathlib import Path
from nbclient import NotebookClient
from nbformat import read, write, NO_CONVERT

# ------------------------------
# Paths
# ------------------------------
NOTEBOOKS_DIR = "./notebooks"
OUTPUT_DIR = Path("./output")
EDA_DIR = OUTPUT_DIR / "eda"
ANOMALY_DIR = OUTPUT_DIR / "anomaly"

os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(EDA_DIR, exist_ok=True)
os.makedirs(ANOMALY_DIR, exist_ok=True)

# Notebooks to run in sequence
notebooks_to_run = [
    "01_data_exploration.ipynb",
    "02_anomaly_detection.ipynb"
]

# ------------------------------
# Function to execute notebook
# ------------------------------
def run_notebook(nb_path: Path):
    print(f"Running notebook: {nb_path.name} ...")
    with open(nb_path, "r", encoding="utf-8") as f:
        nb = read(f, as_version=NO_CONVERT)

    client = NotebookClient(nb, timeout=600, kernel_name="python3")
    client.execute()

    # Save executed notebook
    executed_path = nb_path.parent / f"executed_{nb_path.name}"
    with open(executed_path, "w", encoding="utf-8") as f:
        write(nb, f)

    print(f"Executed notebook saved to: {executed_path}")
    return executed_path

# ------------------------------
# Run all notebooks sequentially
# ------------------------------
for nb_file in notebooks_to_run:
    nb_path = Path(NOTEBOOKS_DIR) / nb_file
    run_notebook(nb_path)

print("All notebooks executed successfully.")
