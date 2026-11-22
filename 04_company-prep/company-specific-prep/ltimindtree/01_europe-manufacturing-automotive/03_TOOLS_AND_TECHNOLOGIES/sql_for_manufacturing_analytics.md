# SQL for Manufacturing Analytics & Shop-Floor Relational Modeling

## Database Schemas, Complex Window Queries, Downtime Tracking & OEE Computation



---



### 1. Enterprise Relational Schema for Automotive Manufacturing



In automotive IT consulting, relational databases (PostgreSQL, Microsoft SQL Server, Oracle) underpin Manufacturing Execution Systems (MES) and Plant Data Warehouses. The following schema represents a production-grade relational model tracking work orders, machine telemetry, and defect logs.



```sql

-- 1. Stations / Work Centers Table

CREATE TABLE dim_work_center (

    work_center_id VARCHAR(20) PRIMARY KEY,

    line_name VARCHAR(50) NOT NULL,

    shop_area VARCHAR(30) NOT NULL, -- 'BIW', 'PAINT', 'POWERTRAIN', 'TCF'

    standard_cycle_time_sec NUMERIC(6,2) NOT NULL,

    is_bottleneck BOOLEAN DEFAULT FALSE

);



-- 2. Production Work Orders Table (Released from SAP ERP)

CREATE TABLE fact_production_order (

    order_id VARCHAR(30) PRIMARY KEY,

    vin VARCHAR(17) UNIQUE NOT NULL,

    model_code VARCHAR(20) NOT NULL,

    order_status VARCHAR(20) NOT NULL, -- 'PLANNED', 'IN_PROGRESS', 'COMPLETED', 'HOLD'

    scheduled_start TIMESTAMP WITH TIME ZONE NOT NULL,

    actual_start TIMESTAMP WITH TIME ZONE,

    actual_completion TIMESTAMP WITH TIME ZONE

);



-- 3. High-Frequency Station Telemetry & Cycle Execution

CREATE TABLE fact_station_execution (

    execution_id BIGSERIAL PRIMARY KEY,

    order_id VARCHAR(30) REFERENCES fact_production_order(order_id),

    work_center_id VARCHAR(20) REFERENCES dim_work_center(work_center_id),

    cycle_start_time TIMESTAMP WITH TIME ZONE NOT NULL,

    cycle_end_time TIMESTAMP WITH TIME ZONE NOT NULL,

    measured_cycle_time_sec NUMERIC(8,2) NOT NULL,

    operator_badge_id VARCHAR(20),

    torque_actual_nm NUMERIC(6,2),

    pass_fail_status VARCHAR(10) CHECK (pass_fail_status IN ('PASS', 'FAIL', 'REWORK'))

);



-- 4. Unplanned Downtime & Machine Stoppage Events

CREATE TABLE fact_machine_downtime (

    downtime_id BIGSERIAL PRIMARY KEY,

    work_center_id VARCHAR(20) REFERENCES dim_work_center(work_center_id),

    breakdown_start TIMESTAMP WITH TIME ZONE NOT NULL,

    breakdown_end TIMESTAMP WITH TIME ZONE,

    duration_minutes NUMERIC(8,2),

    fault_code VARCHAR(30) NOT NULL,

    failure_category VARCHAR(30) NOT NULL, -- 'MECHANICAL', 'ELECTRICAL', 'PLC_FAULT', 'STARVATION'

    technician_notes TEXT

);



-- 5. Part Quality & Defect Logs

CREATE TABLE fact_quality_defects (

    defect_id BIGSERIAL PRIMARY KEY,

    execution_id BIGINT REFERENCES fact_station_execution(execution_id),

    defect_code VARCHAR(20) NOT NULL,

    defect_description VARCHAR(100),

    disposition VARCHAR(20) NOT NULL, -- 'SCRAP', 'REWORK_OFFLINE', 'CONCESSION'

    logged_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP

);

```



---



### 2. High-Yield Complex SQL Queries for Technical Interviews



#### Query 1: Running Downtime Accumulation & Lead/Lag Shift Analysis

*Business Problem*: Identify consecutive machine breakdowns where the machine faulted again within 15 minutes of being "repaired", indicating poor maintenance quality.



```sql

WITH downtime_lagged AS (

    SELECT 

        downtime_id,

        work_center_id,

        breakdown_start,

        breakdown_end,

        duration_minutes,

        fault_code,

        LAG(breakdown_end) OVER (

            PARTITION BY work_center_id 

            ORDER BY breakdown_start

        ) AS prev_breakdown_end

    FROM fact_machine_downtime

    WHERE breakdown_start >= CURRENT_DATE - INTERVAL '30 days'

)

SELECT 

    work_center_id,

    fault_code,

    breakdown_start,

    prev_breakdown_end,

    ROUND(EXTRACT(EPOCH FROM (breakdown_start - prev_breakdown_end))/60, 2) AS minutes_since_last_fix,

    duration_minutes AS current_downtime_min

FROM downtime_lagged

WHERE prev_breakdown_end IS NOT NULL 

  AND EXTRACT(EPOCH FROM (breakdown_start - prev_breakdown_end))/60 < 15.0

ORDER BY work_center_id, breakdown_start;

```



#### Query 2: Shift-Wise OEE Component Breakdown

*Business Problem*: Compute Availability, Performance, and Quality by line for each 8-hour shift (Planned shift time: 480 mins = 28,800 sec; Standard cycle time: 60 sec).



```sql

WITH shift_production AS (

    SELECT 

        w.line_name,

        DATE_TRUNC('day', e.cycle_start_time) AS shift_date,

        COUNT(e.execution_id) AS total_cycles,

        SUM(CASE WHEN e.pass_fail_status = 'PASS' THEN 1 ELSE 0 END) AS good_parts,

        SUM(e.measured_cycle_time_sec) AS total_operating_time_sec,

        AVG(w.standard_cycle_time_sec) AS ideal_cycle_time_sec

    FROM fact_station_execution e

    JOIN dim_work_center w ON e.work_center_id = w.work_center_id

    WHERE e.cycle_start_time >= CURRENT_DATE - INTERVAL '7 days'

    GROUP BY w.line_name, DATE_TRUNC('day', e.cycle_start_time)

),

shift_downtime AS (

    SELECT 

        w.line_name,

        DATE_TRUNC('day', d.breakdown_start) AS shift_date,

        COALESCE(SUM(d.duration_minutes * 60), 0) AS total_downtime_sec

    FROM fact_machine_downtime d

    JOIN dim_work_center w ON d.work_center_id = w.work_center_id

    WHERE d.breakdown_start >= CURRENT_DATE - INTERVAL '7 days'

    GROUP BY w.line_name, DATE_TRUNC('day', d.breakdown_start)

)

SELECT 

    p.line_name,

    p.shift_date,

    -- 1. Availability = Operating Time / Planned Time (28,800 sec)

    ROUND(GREATEST(0, (28800.0 - COALESCE(d.total_downtime_sec, 0)) / 28800.0), 4) AS availability_ratio,

    

    -- 2. Performance = (Total Cycles * Ideal Cycle Time) / Operating Time

    ROUND(LEAST(1.0, (p.total_cycles * p.ideal_cycle_time_sec) / NULLIF((28800.0 - COALESCE(d.total_downtime_sec, 0)), 0)), 4) AS performance_ratio,

    

    -- 3. Quality = Good Parts / Total Cycles

    ROUND((p.good_parts::NUMERIC / NULLIF(p.total_cycles, 0)), 4) AS quality_ratio,

    

    -- 4. OEE = A * P * Q

    ROUND(

        (GREATEST(0, (28800.0 - COALESCE(d.total_downtime_sec, 0)) / 28800.0)) *

        (LEAST(1.0, (p.total_cycles * p.ideal_cycle_time_sec) / NULLIF((28800.0 - COALESCE(d.total_downtime_sec, 0)), 0))) *

        (p.good_parts::NUMERIC / NULLIF(p.total_cycles, 0)),

        4

    ) AS calculated_oee

FROM shift_production p

LEFT JOIN shift_downtime d ON p.line_name = d.line_name AND p.shift_date = d.shift_date

ORDER BY p.line_name, p.shift_date DESC;

```



#### Query 3: Identifying Bottleneck Stations via Cumulative Distribution

*Business Problem*: Rank work centers by 95th percentile cycle time relative to rated standard cycle time.



```sql

SELECT 

    work_center_id,

    COUNT(*) AS total_cycles_observed,

    ROUND(AVG(measured_cycle_time_sec), 2) AS mean_cycle_sec,

    ROUND(PERCENTILE_CONT(0.95) WITHIN GROUP (ORDER BY measured_cycle_time_sec)::NUMERIC, 2) AS p95_cycle_sec,

    ROUND(MAX(measured_cycle_time_sec), 2) AS max_cycle_sec,

    DENSE_RANK() OVER (ORDER BY PERCENTILE_CONT(0.95) WITHIN GROUP (ORDER BY measured_cycle_time_sec) DESC) AS bottleneck_rank

FROM fact_station_execution

WHERE cycle_start_time >= CURRENT_DATE - INTERVAL '14 days'

GROUP BY work_center_id

HAVING COUNT(*) > 500;

```

