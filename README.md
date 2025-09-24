# Utility Anomaly Detection Dashboard

Automated anomaly detection and visualization of utility consumption data using **Python, SQL, and Tableau**. This project reduces manual effort, speeds up reporting, and provides actionable insights to stakeholders.

---

## Project Summary

**Situation / Task:**
Manual anomaly detection in energy consumption data was error-prone and delayed reporting.

**Action:**

* Built a **data analysis pipeline** in Python and SQL to process utility data.
* Applied **statistical anomaly detection methods**:

  * Z-score for outlier detection
  * Year-over-Year variance to detect unusual trends
* Designed an **interactive Tableau dashboard** to visualize anomalies for stakeholders.

**Result:**

* Reduced anomaly detection time from **days to hours**
* Improved reporting accuracy
* Increased stakeholder confidence in **data-driven decisions**

---

## Project Highlights

1. **Data Loading & Preprocessing**

   * Cleaned raw utility data
   * Converted timestamps to datetime
   * Handled missing and corrupted values

2. **Descriptive Analysis**

   * Hourly, daily, and monthly consumption summaries
   * Rolling statistics (7-day moving average) for trend smoothing

3. **Anomaly Detection**

   * Identified spikes and dips using Z-score
   * Detected unusual trends year-over-year
   * Combined multiple anomaly signals for accurate detection

4. **Visualization & Reporting**

   * Time series plots, distribution charts, and correlation heatmaps
   * Generated a **PDF EDA report**
   * Tableau-ready CSV outputs for interactive dashboards

---

## Repository Structure

```text
├── data/                        # Raw dataset (excluded via .gitignore)
├── notebooks/
│   ├── 01_data_exploration.ipynb  # EDA and preprocessing
│   └── 02_anomaly_detection.ipynb # Anomaly detection workflow
├── src/                         # Custom Python modules
├── output/
│   ├── eda/                      # EDA reports and summary stats
│   ├── tableau/                  # Tableau-ready CSVs
│   └── anomaly_dashboard.twbx    # Tableau dashboard file
├── reports/                      # Optional reports
├── run_all.py                     # Script to run all notebooks automatically
├── requirements.txt              # Python dependencies
└── README.md
```

---

## Installation & Setup

1. **Clone the repository**

```bash
git clone https://github.com/your-username/utility-anomaly-detection-dashboard.git
cd utility-anomaly-detection-dashboard
```

1. **Install dependencies**

```bash
pip install -r requirements.txt
```

1. **Download and place dataset**

Place the raw utility dataset in:

```text
data/household_power_consumption.txt
```

1. **Run the analysis**

```bash
jupyter notebook notebooks/01_data_exploration.ipynb
jupyter notebook notebooks/02_anomaly_detection.ipynb
```

Or run all scripts at once:

```bash
python run_all.py
```

---

## Outputs

* **EDA Report (PDF)** – Visualizations and statistics of utility consumption.

* **Summary Statistics (CSV)** – Numeric summaries for analysis.

* **Tableau-ready CSVs** – Aggregated data for dashboards:

  * `cleaned_data.csv` – Cleaned hourly dataset
  * `daily_consumption.csv` – Daily consumption with rolling mean
  * `monthly_consumption.csv` – Monthly aggregated consumption
  * `combined_anomalies.csv` – Detected anomalies

* **Tableau Dashboard** – Interactive anomaly detection dashboard (`anomaly_dashboard.twbx`).

---

## Key Insights

* Daily and seasonal patterns in utility consumption
* Strong correlations between energy consumption, voltage, and intensity
* Statistical anomalies highlight unusual spikes and drops
* Rolling averages provide smooth trends for better visualization

---

## Tableau Dashboard Screenshots

| Dashboard Component           | Screenshot                                                      |
| ----------------------------- | --------------------------------------------------------------- |
| **Daily Consumption Trend**   | ![daily\_trend](output/screenshots/daily_trend.png)             |
| **Monthly Consumption Trend** | ![monthly\_trend](output/screenshots/monthly_trend.png)         |
| **Anomaly Explorer**          | ![anomaly\_dashboard](output/screenshots/anomaly_dashboard.png) |

---

## Tableau Integration

1. Open **Tableau Desktop** or **Tableau Public**
2. Connect to the CSVs in `/output/tableau/`
3. Suggested dashboards:

   * **Daily/Monthly Consumption Trends**
   * **Anomaly Explorer** highlighting unusual consumption
   * **Correlation Dashboard** comparing power metrics

---

## Author

**Ritesh Ranjan**
📧 [Gmail](ranjanritesh1729@gmail.com)
🔗 [LinkedIn](https://www.linkedin.com/in/ritesh-nitk/) | [GitHub](https://github.com/Ritesh-GitHub-Ranjan)

---

## 📜 License

This project is licensed under the MIT License – see [LICENSE](LICENSE) for details.
