import numpy as np
import pandas as pd
from datetime import datetime, timedelta

np.random.seed(42)

N_SEGMENTS = 20
DAYS = 180
HOURS = 24
START_DATE = datetime(2024, 1, 1)

rows = []

for seg in range(1, N_SEGMENTS + 1):
    seg_id = f"SEG-{seg:02d}"
    base_vibration = np.random.uniform(1.0, 2.0)
    deterioration_rate = np.random.uniform(0.002, 0.006)
    base_speed = np.random.uniform(25, 40)
    traffic_factor = np.random.uniform(0.8, 1.2)

    for day in range(DAYS):
        for hour in range(HOURS):
            ts = START_DATE + timedelta(days=day, hours=hour)

            # Day/night shift traffic pattern
            is_day = 6 <= hour < 18
            shift = "Day" if is_day else "Night"
            hour_factor = 1.0 if is_day else 0.6

            # Deterioration grows over time
            age_factor = day * deterioration_rate

            vibration = base_vibration + age_factor + np.random.normal(0, 0.15)
            vibration = max(vibration, 0.5)

            vehicle_count = int(np.random.poisson(8 * hour_factor * traffic_factor))

            speed_drop = age_factor * 3.0
            avg_speed = base_speed - speed_drop + np.random.normal(0, 1.5)
            avg_speed = max(avg_speed, 10)

            # Label: repair needed when vibration crosses threshold (with noise)
            threshold = 2.8 + np.random.normal(0, 0.2)
            maintenance_required = int(vibration > threshold)

            rows.append({
                "road_segment_id": seg_id,
                "timestamp": ts,
                "shift": shift,
                "vibration_rms": round(vibration, 3),
                "vehicle_count": vehicle_count,
                "avg_speed": round(avg_speed, 2),
                "maintenance_required": maintenance_required,
            })

df = pd.DataFrame(rows)
df.to_csv("data/raw/haul_road_telemetry.csv", index=False)

print(f"Generated {len(df):,} rows across {N_SEGMENTS} segments")
print(f"Maintenance required rate: {df['maintenance_required'].mean():.1%}")
print(df.head())