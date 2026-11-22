# Full-Length Mock Technical Test (Timed 60-Minute Simulation)
## Comprehensive Assessment: 30 MCQs + 2 SQL Challenges + 1 System Design Scenario

---

### Instructions for Candidate
- **Total Duration**: 60 Minutes
- **Structure**:
  - Section 1: 30 Objective Multiple Choice Questions (30 Marks, ~30 mins)
  - Section 2: 2 Hands-on SQL Queries (20 Marks, ~15 mins)
  - Section 3: 1 System Design Architecture Scenario (20 Marks, ~15 mins)
- **Passing Cutoff**: 55 / 70 (78.5%)

---

### Section 1: 30 Multiple Choice Questions (Sample)

1. *Which of the following represents the correct sequence of vehicle body painting?*
   - A) Topcoat -> Primer -> Cathodic Electrodeposition (CED) -> Clearcoat
   - B) Pretreatment -> Cathodic Electrodeposition (CED) -> Primer -> Basecoat -> Clearcoat
   - C) Clearcoat -> Primer -> Electrodeposition -> Basecoat
   - D) Primer -> Topcoat -> CED -> Sealing
   - *Answer: B*

2. *If an assembly station operates with Availability = 0.85, Performance = 0.90, and Quality = 0.95, what is its OEE?*
   - A) 85.0%
   - B) 72.67%
   - C) 90.0%
   - D) 76.5%
   - *Answer: B (0.85 * 0.90 * 0.95 = 0.72675)*

3. *Which SAP movement type records the consumption of raw materials against a production order (backflushing)?*
   - A) Movement Type 101
   - B) Movement Type 261
   - C) Movement Type 301
   - D) Movement Type 501
   - *Answer: B*

*(Questions 4 to 30 test SQL window queries, Python generator functions, OPC-UA vs MQTT, ASPICE V-model, and EV battery cell formation).*

---

### Section 2: 2 Hands-on SQL Queries

#### Challenge A: Micro-Stop Anomaly Detection
*Write a query on `fact_station_execution` that flags any work center where more than 5 micro-stops (cycle duration between 70s and 180s when standard cycle time is 60s) occurred within any 30-minute rolling window.*

```sql
WITH flagged_cycles AS (
    SELECT 
        work_center_id,
        cycle_start_time,
        measured_cycle_time_sec,
        CASE WHEN measured_cycle_time_sec BETWEEN 70.0 AND 180.0 THEN 1 ELSE 0 END AS is_micro_stop
    FROM fact_station_execution
    WHERE cycle_start_time >= CURRENT_DATE - INTERVAL '1 day'
),
rolling_counts AS (
    SELECT 
        work_center_id,
        cycle_start_time,
        SUM(is_micro_stop) OVER (
            PARTITION BY work_center_id 
            ORDER BY cycle_start_time 
            RANGE BETWEEN INTERVAL '30 minutes' PRECEDING AND CURRENT ROW
        ) AS micro_stops_in_30m
    FROM flagged_cycles
)
SELECT DISTINCT work_center_id, cycle_start_time, micro_stops_in_30m
FROM rolling_counts
WHERE micro_stops_in_30m > 5
ORDER BY work_center_id, cycle_start_time;
```

#### Challenge B: First-Pass Yield (FPY) by Shift
*Compute the First-Pass Yield (percentage of vehicles that passed all stations on the first attempt without rework) for each manufacturing shift.*

```sql
WITH chassis_station_results AS (
    SELECT 
        order_id,
        DATE_TRUNC('day', cycle_start_time) AS shift_date,
        SUM(CASE WHEN pass_fail_status = 'FAIL' OR pass_fail_status = 'REWORK' THEN 1 ELSE 0 END) AS total_failures
    FROM fact_station_execution
    GROUP BY order_id, DATE_TRUNC('day', cycle_start_time)
)
SELECT 
    shift_date,
    COUNT(order_id) AS total_vehicles_started,
    SUM(CASE WHEN total_failures = 0 THEN 1 ELSE 0 END) AS first_pass_vehicles,
    ROUND((SUM(CASE WHEN total_failures = 0 THEN 1 ELSE 0 END)::NUMERIC / COUNT(order_id)) * 100, 2) AS fpy_percentage
FROM chassis_station_results
GROUP BY shift_date
ORDER BY shift_date DESC;
```

---

### Section 3: System Design Scenario

*Scenario*: A European EV OEM wants to deploy an automated battery traceability solution. High-resolution barcode cameras at 24 assembly stations read 2D DataMatrix codes on battery cells moving at 1.2 m/s. 
1. Propose the edge-to-cloud data ingestion architecture.
2. Address network failure handling.
3. Define the database schema for cell-to-pack genealogy.

*Model Answer Rubric*:
- **Edge Layer**: Cognex Industrial Camera -> TCP/IP -> Siemens IPC Edge Gateway -> Edge Python service verifying barcode against whitelist.
- **Resilience**: SQLite local store-and-forward queue buffering up to 72 hours of telemetry during WAN disconnect.
- **Cloud Architecture**: Azure IoT Hub -> Kafka -> Databricks Delta Lake.
- **Genealogy Schema**: Normalized tables linking `Pack_VIN` -> `Module_ID` -> `Cell_Serial_Number` with timestamps and torque/voltage values.
