# Coding & SQL Challenge Bank: Smart Manufacturing & Automotive IT
## 15 Production-Grade Computational and Database Challenges with Full Solutions

---

### Challenge 01 (SQL): Consecutive Station Cycle Time Anomaly Detection
- **Business Context**: On an automotive chassis assembly station, cycle times that fluctuate by more than 15 seconds between consecutive vehicles indicate mechanical binding or operator hesitation.
- **Problem Statement**: Write a SQL query using window functions to calculate the cycle time delta between consecutive completed vehicles on each assembly station, flagging any record where the delta exceeds 15 seconds.
- **Input Schema**: `station_logs(station_id VARCHAR, vin VARCHAR, completed_at TIMESTAMP, cycle_time_sec NUMERIC)`
- **SQL Solution**:
```sql
SELECT
    station_id,
    vin,
    completed_at,
    cycle_time_sec,
    LAG(cycle_time_sec, 1) OVER (
        PARTITION BY station_id 
        ORDER BY completed_at
    ) AS prev_cycle_time_sec,
    ROUND(
        ABS(cycle_time_sec - LAG(cycle_time_sec, 1) OVER (
            PARTITION BY station_id 
            ORDER BY completed_at
        )), 2
    ) AS cycle_time_delta_sec,
    CASE
        WHEN ABS(cycle_time_sec - LAG(cycle_time_sec, 1) OVER (
            PARTITION BY station_id 
            ORDER BY completed_at
        )) > 15.0 THEN 'ANOMALY_DRIFT'
        ELSE 'NOMINAL'
    END AS telemetry_status
FROM station_logs
WHERE completed_at >= CURRENT_DATE - INTERVAL '1 day'
ORDER BY station_id, completed_at;
```

---

### Challenge 02 (SQL): Cumulative Shift Downtime and Pareto Loss Analysis
- **Business Context**: Plant operations managers need to identify which machine stoppage causes account for 80% of cumulative downtime during the shift.
- **Problem Statement**: Aggregate total downtime minutes by failure reason and calculate running cumulative downtime and cumulative percentage.
- **Input Schema**: `machine_downtime_events(event_id INT, station_id VARCHAR, failure_reason VARCHAR, downtime_minutes NUMERIC, event_time TIMESTAMP)`
- **SQL Solution**:
```sql
WITH reason_totals AS (
    SELECT
        failure_reason,
        SUM(downtime_minutes) AS total_downtime_min
    FROM machine_downtime_events
    WHERE event_time >= CURRENT_DATE - INTERVAL '7 days'
    GROUP BY failure_reason
)
SELECT
    failure_reason,
    total_downtime_min,
    SUM(total_downtime_min) OVER (ORDER BY total_downtime_min DESC) AS cumulative_downtime_min,
    ROUND(
        100.0 * SUM(total_downtime_min) OVER (ORDER BY total_downtime_min DESC) / 
        SUM(total_downtime_min) OVER (), 
        2
    ) AS cumulative_percentage
FROM reason_totals
ORDER BY total_downtime_min DESC;
```

---

### Challenge 03 (SQL): Daily Overall Equipment Effectiveness (OEE) by Work Center
- **Business Context**: OEE measures machine productivity across Availability, Performance, and Quality.
- **Problem Statement**: Calculate daily OEE for each work center given planned production time, operating time, ideal cycle time, total parts produced, and scrap parts.
- **Formula**:
  $$\text{Availability} = \frac{\text{operating\_time}}{\text{planned\_time}}$$
  $$\text{Performance} = \frac{\text{total\_parts} \times \text{ideal\_cycle\_time\_sec}}{\text{operating\_time} \times 60}$$
  $$\text{Quality} = \frac{\text{total\_parts} - \text{scrap\_parts}}{\text{total\_parts}}$$
  $$\text{OEE} = \text{Availability} \times \text{Performance} \times \text{Quality}$$
- **SQL Solution**:
```sql
SELECT
    work_center_id,
    production_date,
    ROUND(operating_time_min / NULLIF(planned_time_min, 0), 4) AS availability,
    ROUND((total_units * ideal_cycle_sec) / NULLIF(operating_time_min * 60.0, 0), 4) AS performance,
    ROUND((total_units - scrap_units) / NULLIF(total_units, 0), 4) AS quality,
    ROUND(
        (operating_time_min / NULLIF(planned_time_min, 0)) *
        ((total_units * ideal_cycle_sec) / NULLIF(operating_time_min * 60.0, 0)) *
        ((total_units - scrap_units) / NULLIF(total_units, 0)), 
        4
    ) AS oee_score
FROM daily_production_summary
WHERE production_date >= CURRENT_DATE - INTERVAL '30 days';
```

---

### Challenge 04 (SQL): Recursive Bill of Materials (BOM) Traversal
- **Problem Statement**: Automotive assemblies contain multi-level nested subassemblies (e.g., Car -> Suspension -> Strut Assembly -> Coil Spring). Write a recursive CTE to traverse all levels of a BOM and compute the total quantity of each subcomponent needed to manufacture 1 finished vehicle.
- **Input Schema**: `bom_relationships(parent_part VARCHAR, child_part VARCHAR, quantity_per_parent NUMERIC)`
- **SQL Solution**:
```sql
WITH RECURSIVE bom_tree AS (
    -- Anchor member: top-level finished vehicle
    SELECT
        parent_part,
        child_part,
        quantity_per_parent,
        1 AS bom_level,
        CAST(child_part AS VARCHAR(255)) AS part_path
    FROM bom_relationships
    WHERE parent_part = 'VEHICLE_MODEL_X'
    
    UNION ALL
    
    -- Recursive member: expand children
    SELECT
        b.parent_part,
        b.child_part,
        t.quantity_per_parent * b.quantity_per_parent AS quantity_per_parent,
        t.bom_level + 1 AS bom_level,
        CAST(t.part_path || ' -> ' || b.child_part AS VARCHAR(255)) AS part_path
    FROM bom_relationships b
    JOIN bom_tree t ON b.parent_part = t.child_part
)
SELECT
    child_part,
    bom_level,
    SUM(quantity_per_parent) AS total_required_quantity,
    part_path
FROM bom_tree
GROUP BY child_part, bom_level, part_path
ORDER BY bom_level, child_part;
```

---

### Challenge 05 (SQL): Shop-Floor Bottleneck Station Identification
- **Problem Statement**: Identify the single bottleneck station in an assembly line by calculating the 90th percentile cycle time for each station over the past week and ranking them.
- **SQL Solution**:
```sql
SELECT
    station_id,
    COUNT(vin) AS units_processed,
    ROUND(AVG(cycle_time_sec), 2) AS avg_cycle_sec,
    ROUND(PERCENTILE_CONT(0.90) WITHIN GROUP (ORDER BY cycle_time_sec)::NUMERIC, 2) AS p90_cycle_sec,
    ROUND(MAX(cycle_time_sec), 2) AS max_cycle_sec,
    DENSE_RANK() OVER (
        ORDER BY PERCENTILE_CONT(0.90) WITHIN GROUP (ORDER BY cycle_time_sec) DESC
    ) AS bottleneck_rank
FROM station_execution_logs
WHERE completed_at >= CURRENT_DATE - INTERVAL '7 days'
GROUP BY station_id
ORDER BY bottleneck_rank;
```

---

### Challenge 06 (Python): Real-Time Sensor Telemetry Rolling Z-Score Anomaly Detector
- **Problem Statement**: Implement a Python class that processes streaming temperature and vibration sensor points, computing a rolling Z-score over a sliding window without memory leaks.
- **Python Solution**:
```python
import collections
import math

class TelemetryAnomalyDetector:
    def __init__(self, window_size: int = 50, z_threshold: float = 3.0):
        self.window_size = window_size
        self.z_threshold = z_threshold
        self.window = collections.deque(maxlen=window_size)
        self.running_sum = 0.0
        self.running_sq_sum = 0.0

    def process_reading(self, timestamp: float, value: float) -> dict:
        is_anomaly = False
        z_score = 0.0

        if len(self.window) >= 10:
            mean = self.running_sum / len(self.window)
            variance = (self.running_sq_sum / len(self.window)) - (mean ** 2)
            std_dev = math.sqrt(max(0.0, variance))
            
            if std_dev > 1e-6:
                z_score = (value - mean) / std_dev
                if abs(z_score) > self.z_threshold:
                    is_anomaly = True

        # Update running window and sums
        if len(self.window) == self.window_size:
            evicted = self.window[0]
            self.running_sum -= evicted
            self.running_sq_sum -= evicted ** 2

        self.window.append(value)
        self.running_sum += value
        self.running_sq_sum += value ** 2

        return {
            "timestamp": timestamp,
            "value": value,
            "z_score": round(z_score, 2),
            "is_anomaly": is_anomaly
        }
```

---

### Challenge 07 (Python): 2-Parameter Weibull Machine Failure Probability & MTBF
- **Problem Statement**: Write a Python module to compute the cumulative failure probability $F(t)$ and hazard rate $\lambda(t)$ for stamping press bearings given shape parameter $\beta$ and scale parameter $\eta$.
- **Python Solution**:
```python
import math

def weibull_reliability_metrics(beta: float, eta: float, time_hours: float) -> dict:
    """
    Computes Weibull cumulative failure probability, reliability, and hazard rate.
    beta < 1: infant mortality
    beta = 1: random failure (exponential)
    beta > 1: wear-out failure
    """
    if beta <= 0 or eta <= 0 or time_hours < 0:
        raise ValueError("Parameters beta, eta, and time_hours must be positive.")

    exponent = (time_hours / eta) ** beta
    reliability = math.exp(-exponent)
    cum_failure_prob = 1.0 - reliability
    hazard_rate = (beta / eta) * ((time_hours / eta) ** (beta - 1))
    # Characteristic MTBF = eta * Gamma(1 + 1/beta)
    mtbf = eta * math.gamma(1.0 + (1.0 / beta))

    return {
        "operating_hours": time_hours,
        "failure_probability": round(cum_failure_prob, 4),
        "reliability": round(reliability, 4),
        "hazard_rate": round(hazard_rate, 6),
        "calculated_mtbf": round(mtbf, 2)
    }
```

---

### Challenge 08 (Python): Assembly Line Workstation Allocation (Greedy Heuristic)
- **Problem Statement**: Given a set of automotive assembly tasks with execution times and a target Takt time of 60 seconds, allocate tasks to the minimum number of sequential workstations such that no station exceeds Takt time.
- **Python Solution**:
```python
def balance_assembly_stations(tasks: list[dict], takt_time_sec: float = 60.0) -> list[list[dict]]:
    """
    Greedy bin-packing allocation for assembly line tasks.
    tasks: list of {"task_id": "T01", "duration_sec": 24.5}
    """
    stations = []
    current_station = []
    current_station_time = 0.0

    for task in tasks:
        dur = task["duration_sec"]
        if dur > takt_time_sec:
            raise ValueError(f"Task {task['task_id']} duration ({dur}s) exceeds Takt time ({takt_time_sec}s).")

        if current_station_time + dur <= takt_time_sec:
            current_station.append(task)
            current_station_time += dur
        else:
            stations.append(current_station)
            current_station = [task]
            current_station_time = dur

    if current_station:
        stations.append(current_station)

    return stations
```

---

### Challenge 09 (Python): Ingesting and Parsing Edge MQTT JSON Telemetry Payloads
- **Problem Statement**: Edge IoT gateways stream JSON payloads containing timestamped sensor arrays. Write an ingestion function that validates schema completeness, extracts metrics, and ignores corrupted payloads.
- **Python Solution**:
```python
import json
from datetime import datetime

REQUIRED_FIELDS = {"gateway_id", "timestamp", "sensors"}

def parse_mqtt_telemetry(raw_payload: str) -> dict | None:
    try:
        data = json.loads(raw_payload)
    except json.JSONDecodeError:
        return None

    if not REQUIRED_FIELDS.issubset(data.keys()):
        return None

    try:
        ts = datetime.fromisoformat(data["timestamp"])
    except (ValueError, TypeError):
        return None

    cleaned_readings = []
    for s in data.get("sensors", []):
        tag = s.get("tag")
        val = s.get("value")
        if tag and isinstance(val, (int, float)):
            cleaned_readings.append({"tag": tag, "value": float(val)})

    return {
        "gateway_id": data["gateway_id"],
        "timestamp_utc": ts,
        "readings": cleaned_readings
    }
```

---

### Challenge 10 (Python): Fast Fourier Transform (FFT) Spindle Peak Frequency Detector
- **Problem Statement**: Extract the dominant rotational vibration frequencies from a 1D accelerometer time-series array using SciPy/NumPy FFT.
- **Python Solution**:
```python
import numpy as np

def detect_vibration_peaks(signal: np.ndarray, sampling_rate_hz: float = 10000.0, top_k: int = 3) -> list[tuple[float, float]]:
    n = len(signal)
    if n == 0:
        return []

    # Apply Hann window to reduce spectral leakage
    windowed = signal * np.hanning(n)
    fft_vals = np.fft.rfft(windowed)
    fft_freqs = np.fft.rfftfreq(n, d=1.0 / sampling_rate_hz)
    magnitudes = (2.0 / n) * np.abs(fft_vals)

    # Find top_k peak indices
    peak_indices = np.argsort(magnitudes)[::-1][:top_k]
    return [(round(float(fft_freqs[idx]), 2), round(float(magnitudes[idx]), 4)) for idx in peak_indices]
```

---

### Challenge 11 (SQL): Machine MTBF and MTTR Calculation
- **Problem Statement**: For each machine in a stamping shop, calculate total operating uptime, count of breakdown failures, total repair downtime, Mean Time Between Failures (MTBF), and Mean Time to Repair (MTTR).
- **SQL Solution**:
```sql
SELECT
    machine_id,
    SUM(CASE WHEN status = 'RUNNING' THEN duration_minutes ELSE 0 END) AS total_uptime_min,
    SUM(CASE WHEN status = 'BREAKDOWN' THEN duration_minutes ELSE 0 END) AS total_downtime_min,
    COUNT(CASE WHEN status = 'BREAKDOWN' THEN 1 END) AS breakdown_count,
    ROUND(
        SUM(CASE WHEN status = 'RUNNING' THEN duration_minutes ELSE 0 END) / 
        NULLIF(COUNT(CASE WHEN status = 'BREAKDOWN' THEN 1 END), 0), 
        2
    ) AS mtbf_minutes,
    ROUND(
        SUM(CASE WHEN status = 'BREAKDOWN' THEN duration_minutes ELSE 0 END) / 
        NULLIF(COUNT(CASE WHEN status = 'BREAKDOWN' THEN 1 END), 0), 
        2
    ) AS mttr_minutes
FROM machine_status_logs
WHERE logged_at >= CURRENT_DATE - INTERVAL '30 days'
GROUP BY machine_id;
```

---

### Challenge 12 (SQL): End-to-End Vehicle Traceability and Genealogy
- **Problem Statement**: Write a query retrieving the full assembly genealogy for a given chassis VIN, including the engine serial number, battery pack ID, and operator IDs who completed each assembly station.
- **SQL Solution**:
```sql
SELECT
    v.vin,
    v.model_code,
    e.serial_number AS engine_serial,
    b.battery_pack_id,
    s.station_name,
    s.operation_sequence,
    l.operator_id,
    l.torque_measured_nm,
    l.completed_at
FROM vehicles v
JOIN engine_bindings e ON v.vin = e.vin
LEFT JOIN battery_bindings b ON v.vin = b.vin
JOIN station_execution_logs l ON v.vin = l.vin
JOIN assembly_stations s ON l.station_id = s.station_id
WHERE v.vin = 'WAUZZZ8V1KA001234'
ORDER BY s.operation_sequence;
```

---

### Challenge 13 (Python): Memory-Efficient Generator for Multi-Gigabyte EOL Test Logs
- **Problem Statement**: Author a streaming generator that processes a 10 GB end-of-line test trace log without exceeding 50 MB of RAM.
- **Python Solution**:
```python
def stream_and_filter_eol_logs(file_path: str, target_test_name: str):
    """
    Yields parsed records matching target_test_name line by line.
    """
    with open(file_path, "r", encoding="utf-8") as f:
        header = f.readline().strip().split(",")
        test_col_idx = header.index("test_name")
        result_col_idx = header.index("result")

        for line in f:
            fields = line.strip().split(",")
            if len(fields) > test_col_idx and fields[test_col_idx] == target_test_name:
                yield {
                    "vin": fields[0],
                    "timestamp": fields[1],
                    "test_name": fields[test_col_idx],
                    "result": fields[result_col_idx]
                }
```

---

### Challenge 14 (Python): Vehicle Identification Number (VIN) Checksum Validator (ISO 3779)
- **Problem Statement**: Write a Python function validating the 9th check digit of a 17-character VIN according to ISO 3779 standards.
- **Python Solution**:
```python
TRANSLITERATION_KEY = {
    'A': 1, 'B': 2, 'C': 3, 'D': 4, 'E': 5, 'F': 6, 'G': 7, 'H': 8,
    'J': 1, 'K': 2, 'L': 3, 'M': 4, 'N': 5, 'P': 7, 'R': 9,
    'S': 2, 'T': 3, 'U': 4, 'V': 5, 'W': 6, 'X': 7, 'Y': 8, 'Z': 9
}
WEIGHTS = [8, 7, 6, 5, 4, 3, 2, 10, 0, 9, 8, 7, 6, 5, 4, 3, 2]

def validate_vin(vin: str) -> bool:
    if len(vin) != 17 or any(c in "IOQ" for c in vin.upper()):
        return False

    vin = vin.upper()
    total = 0
    for i in range(17):
        char = vin[i]
        val = int(char) if char.isdigit() else TRANSLITERATION_KEY.get(char, 0)
        total += val * WEIGHTS[i]

    remainder = total % 11
    expected_check = 'X' if remainder == 10 else str(remainder)
    return vin[8] == expected_check
```

---

### Challenge 15 (SQL): Automated Scrap Rate Anomaly Alerting
- **Problem Statement**: Author a SQL query that monitors weekly scrap rates by workstation and flags any station where the current week's scrap rate exceeds the 4-week moving average scrap rate by more than 50%.
- **SQL Solution**:
```sql
WITH weekly_scrap AS (
    SELECT
        station_id,
        DATE_TRUNC('week', production_date) AS prod_week,
        SUM(scrap_units) AS scrap_count,
        SUM(total_units) AS total_count,
        ROUND(100.0 * SUM(scrap_units) / NULLIF(SUM(total_units), 0), 2) AS scrap_rate_pct
    FROM workstation_production_logs
    GROUP BY station_id, DATE_TRUNC('week', production_date)
),
moving_averages AS (
    SELECT
        station_id,
        prod_week,
        scrap_rate_pct,
        ROUND(AVG(scrap_rate_pct) OVER (
            PARTITION BY station_id 
            ORDER BY prod_week 
            ROWS BETWEEN 4 PRECEDING AND 1 PRECEDING
        ), 2) AS prev_4wk_avg_scrap_rate
    FROM weekly_scrap
)
SELECT
    station_id,
    prod_week,
    scrap_rate_pct,
    prev_4wk_avg_scrap_rate,
    CASE
        WHEN prev_4wk_avg_scrap_rate > 0 
         AND scrap_rate_pct > (1.5 * prev_4wk_avg_scrap_rate) THEN 'HIGH_SCRAP_ALERT'
        ELSE 'NORMAL'
    END AS alert_status
FROM moving_averages
ORDER BY station_id, prod_week DESC;
```
