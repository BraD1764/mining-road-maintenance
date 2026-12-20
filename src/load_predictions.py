import os
import pandas as pd
import numpy as np
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sklearn.ensemble import RandomForestClassifier

load_dotenv()

# --- Load + features ---
df = pd.read_csv("data/raw/haul_road_telemetry.csv", parse_dates=["timestamp"])
df = df.sort_values(["road_segment_id", "timestamp"])

df["vibration_trend"] = (
    df.groupby("road_segment_id")["vibration_rms"]
      .transform(lambda x: x.rolling(24, min_periods=1).mean())
)
df["speed_drop_ratio"] = df["avg_speed"] / (
    df.groupby("road_segment_id")["avg_speed"].transform("median")
)
df["is_day_shift"] = (df["shift"] == "Day").astype(int)

features = [
    "vibration_rms",
    "vibration_trend",
    "vehicle_count",
    "avg_speed",
    "speed_drop_ratio",
    "is_day_shift",
]

# --- Train on full data ---
model = RandomForestClassifier(
    n_estimators=200,
    max_depth=10,
    min_samples_leaf=5,
    class_weight="balanced",
    random_state=42,
    n_jobs=-1,
)
model.fit(df[features], df["maintenance_required"])

df["predicted_prob"] = model.predict_proba(df[features])[:, 1]
df["risk_level"] = pd.cut(
    df["predicted_prob"],
    bins=[-0.01, 0.3, 0.6, 1.0],
    labels=["Low", "Medium", "High"],
).astype(str)

# --- Write to Supabase ---
out_cols = ["road_segment_id", "timestamp", "predicted_prob", "risk_level", "vibration_rms", "avg_speed"]
engine = create_engine(os.getenv("DB_CONNECTION"))

df[out_cols].to_sql(
    "road_maintenance_predictions",
    engine,
    if_exists="replace",
    index=False,
    chunksize=2000,
)

print(f"Wrote {len(df):,} rows to road_maintenance_predictions")