# Mining Road Maintenance Prediction

Predictive haul road maintenance for open-pit mining using Python, SQL (PostgreSQL/Supabase), and Power BI.

## Problem

Haul road maintenance relies on visual inspections and driver reports, leading to under-maintenance (safety risk, equipment damage) and over-maintenance (wasted resources). Data sits in separate systems, so managers lack a single source of truth for deciding which road segment needs attention next.

## Solution

- **Python**: Cleans truck telemetry (vibration, speed, vehicle count), engineers time-series features, trains a Random Forest classifier, and writes predictions to Supabase.
- **SQL**: Two views (`v_current_road_risk`, `v_high_risk_by_shift`) aggregate predictions so Power BI loads quickly.
- **Power BI**: 3-page dashboard (Overview, Trends, Scheduling) for dispatch and maintenance teams.

## Architecture

Telemetry CSV → Python (pandas, scikit-learn) → Supabase (PostgreSQL) → SQL Views → Power BI

## Project Structure

mining-road-maintenance/
├── data/raw/ # Synthetic telemetry (gitignored)
├── notebooks/
│ ├── 01_eda.ipynb # Exploratory data analysis
│ └── 02_model.ipynb # Feature engineering + Random Forest
├── sql/views.sql # SQL views for Power BI
├── powerbi/road_maintenance.pbix
├── src/
│ ├── generate_data.py # Synthetic data generator
│ ├── test_connection.py # DB connectivity check
│ └── load_predictions.py # Trains model + writes predictions to Supabase
├── requirements.txt
└── README.md


## How to Run

 1. Clone the repo
 2. Create a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate   # Windows
   source .venv/bin/activate  # Mac/Linux

3. Install dependencies:
  pip install -r requirements.txt

4. Create .env in the root with your Supabase connection string:
DB_CONNECTION=postgresql://postgres.[ref]:[password]@aws-0-[region].pooler.supabase.com:5432/postgres

5. Generate data:
 python src/generate_data.py

6. Run the modeling notebook (notebooks/02_model.ipynb) or just run:
 python src/load_predictions.py

7. Run sql/views.sql in Supabase SQL Editor

8. Open powerbi/road_maintenance.pbix in Power BI Desktop

Model Results

Model: Random Forest (200 trees, max depth 10, balanced class weights)
AUC: 0.98
Features: vibration_rms, vibration_trend, speed_drop_ratio, avg_speed, vehicle_count, is_day_shift
Top signals: vibration_rms and vibration_trend dominate importance

Dashboard Pages

Overview — KPI card (high-risk segment count), bar chart of probability by segment, date slicer
Trends — scatter of avg_speed vs predicted_prob, colored by risk level
Scheduling — table of segments with risk level, probability, speed, vibration


Status

☑ Phase 0: Setup
☑ Phase 1: Synthetic data
☑ Phase 2: Python modeling
☑ Phase 3: SQL layer
☑ Phase 4: Power BI dashboard