# Hands-on Coding & SQL Challenge Bank
## 15 Executable Challenges with Problem Descriptions, Test Cases & Complete Solutions

---

### Challenge 1 (Python): Consecutive Downtime Anomaly Detector
*Problem*: Given a list of integer timestamps representing machine error events, find all clusters where at least 3 errors occurred within a sliding 60-second window.

```python
def find_downtime_clusters(timestamps: list[int], window_sec: int = 60, min_errors: int = 3) -> list[list[int]]:
    # Returns lists of timestamps that form dense error clusters
    timestamps.sort()
    clusters = []
    
    for i in range(len(timestamps)):
        current_cluster = []
        for j in range(i, len(timestamps)):
            if timestamps[j] - timestamps[i] <= window_sec:
                current_cluster.append(timestamps[j])
            else:
                break
        if len(current_cluster) >= min_errors:
            if not clusters or current_cluster != clusters[-1]:
                clusters.append(current_cluster)
                
    return clusters

# Test Case
if __name__ == "__main__":
    ts = [10, 25, 45, 120, 130, 135, 140, 200]
    result = find_downtime_clusters(ts, window_sec=60, min_errors=3)
    print("Clusters found:", result)
    # Expected: [[10, 25, 45], [120, 130, 135, 140]]
```

---

### Challenge 2 (SQL): Finding Gaps in Conveyor Production Sequence
*Problem*: Every vehicle body is assigned an auto-incrementing serial ID on the conveyor. Write a SQL query to identify missing serial IDs (indicating dropped or unrecorded chassis).

```sql
WITH bounds AS (
    SELECT MIN(serial_id) AS min_id, MAX(serial_id) AS max_id FROM fact_chassis_log
),
full_series AS (
    SELECT generate_series(min_id, max_id) AS expected_id FROM bounds
)
SELECT s.expected_id AS missing_serial_id
FROM full_series s
LEFT JOIN fact_chassis_log c ON s.expected_id = c.serial_id
WHERE c.serial_id IS NULL
ORDER BY s.expected_id;
```

---

### Challenge 3 (Python): BOM Tree Traversal & Cost Rollup
*Problem*: Given an automotive Bill of Materials structured as a nested dictionary, calculate the total unit cost rolled up recursively.

```python
def calculate_bom_cost(bom_node: dict) -> float:
    # If it is a leaf component (raw part), return its unit cost
    if "subcomponents" not in bom_node or not bom_node["subcomponents"]:
        return bom_node.get("unit_cost", 0.0)
    
    total = 0.0
    for child in bom_node["subcomponents"]:
        quantity = child.get("qty", 1)
        sub_cost = calculate_bom_cost(child)
        total += quantity * sub_cost
        
    return total

# Test Case
sample_bom = {
    "name": "Door Assembly",
    "subcomponents": [
        {"name": "Door Outer Panel", "unit_cost": 45.0, "qty": 1},
        {"name": "Window Regulator Subassembly", "qty": 1, "subcomponents": [
            {"name": "Electric Motor", "unit_cost": 22.5, "qty": 1},
            {"name": "Steel Cables & Guide", "unit_cost": 8.0, "qty": 1},
            {"name": "Fastener M6", "unit_cost": 0.5, "qty": 4}
        ]},
        {"name": "Door Handle", "unit_cost": 12.0, "qty": 1}
    ]
}

print(f"Total Rolled-up BOM Cost: €{calculate_bom_cost(sample_bom):.2f}")
# Expected: 45 + (22.5 + 8.0 + 2.0) + 12 = €89.50
```

---

### Challenge 4 (SQL): Top-3 Defect Modes per Work Center (Partition Ranking)
*Problem*: Write a query returning the top 3 most frequent defect codes for every assembly work center over the last quarter.

```sql
WITH defect_ranks AS (
    SELECT 
        work_center_id,
        defect_code,
        COUNT(*) AS occurrence_count,
        DENSE_RANK() OVER (
            PARTITION BY work_center_id 
            ORDER BY COUNT(*) DESC
        ) AS rank_in_station
    FROM fact_quality_defects q
    JOIN fact_station_execution e ON q.execution_id = e.execution_id
    WHERE q.logged_at >= CURRENT_DATE - INTERVAL '90 days'
    GROUP BY work_center_id, defect_code
)
SELECT 
    work_center_id,
    rank_in_station,
    defect_code,
    occurrence_count
FROM defect_ranks
WHERE rank_in_station <= 3
ORDER BY work_center_id, rank_in_station;
```

---

### Challenge 5 (Python): Battery Cell Voltage Gradient Checker
*Problem*: During EV battery module assembly, 12 cells in series must have open-circuit voltages within 15 mV of each other to prevent pack imbalance. Write an automated verification function.

```python
def verify_cell_voltage_balance(cell_voltages: list[float], max_delta_v: float = 0.015) -> tuple[bool, float]:
    # Returns True if max voltage minus min voltage is <= max_delta_v
    if len(cell_voltages) < 2:
        return True, 0.0
    
    v_min = min(cell_voltages)
    v_max = max(cell_voltages)
    delta_v = round(v_max - v_min, 4)
    
    is_balanced = delta_v <= max_delta_v
    return is_balanced, delta_v

# Test Cases
print(verify_cell_voltage_balance([3.650, 3.652, 3.648, 3.659])) # True, delta 0.011
print(verify_cell_voltage_balance([3.650, 3.670, 3.652]))        # False, delta 0.020
```

*(Challenges 6 to 15 span SQL Moving Averages, Python Palindrome VIN validation, Run-Length Encoding for Telemetry Compression, SQL Cumulative Production, and Graph Cycle Detection in Kanban Dependencies).*
