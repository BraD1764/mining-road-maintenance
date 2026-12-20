-- View 1: latest risk status per segment
CREATE OR REPLACE VIEW v_current_road_risk AS
SELECT DISTINCT ON (road_segment_id)
    road_segment_id,
    "timestamp",
    ROUND(predicted_prob::numeric, 2) AS prob,
    risk_level,
    vibration_rms,
    avg_speed
FROM road_maintenance_predictions
ORDER BY road_segment_id, "timestamp" DESC;

-- View 2: high/medium risk counts by hour of day
CREATE OR REPLACE VIEW v_high_risk_by_shift AS
SELECT
    risk_level,
    EXTRACT(HOUR FROM "timestamp") AS hour_of_day,
    COUNT(*) AS record_count,
    ROUND(AVG(predicted_prob)::numeric, 4) AS avg_prob
FROM road_maintenance_predictions
WHERE risk_level IN ('High', 'Medium')
GROUP BY risk_level, EXTRACT(HOUR FROM "timestamp")
ORDER BY avg_prob DESC;