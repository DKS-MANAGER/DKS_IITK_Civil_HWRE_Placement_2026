# Manufacturing Dashboards: Advanced Excel & Power BI DAX

## Key Plant KPIs, Advanced Excel Formulas & Production-Grade DAX Metrics



---



### 1. Advanced Excel Engineering Functions for Plant Analysts



In consulting workshops, Excel remains the ubiquitous tool for rapid prototyping, financial reconciliation, and shop-floor data slicing.



#### Key Functions & Patterns:

1. **`XLOOKUP` (Two-Way Dynamic Search)**:

   ```excel

   =XLOOKUP(A2, dim_parts[part_number], dim_parts[unit_cost_eur], "Part Not Found", 0)

   ```

   *Advantage over VLOOKUP*: Does not require the lookup column to be on the left; defaults to exact match; does not break when columns are inserted.



2. **`INDEX` / `MATCH` (Two-Dimensional Matrix Slicing)**:

   ```excel

   =INDEX(tbl_cycle_times, MATCH(B2, tbl_models[model_code], 0), MATCH(C2, tbl_stations[station_name], 0))

   ```



3. **Dynamic Array Formulas (`FILTER`, `UNIQUE`, `SORT`)**:

   ```excel

   =SORT(FILTER(tbl_defects, (tbl_defects[severity]="CRITICAL") * (tbl_defects[shift]="SHIFT_1")), 3, -1)

   ```



---



### 2. Core Manufacturing KPI Formulations



```

+---------------------------------------------------------------------------------------------------+

|                                  CORE MANUFACTURING METRIC DEFINITIONS                            |

+---------------------------------------------------------------------------------------------------+

| 1. OVERALL EQUIPMENT EFFECTIVENESS (OEE):                                                         |

|    OEE = Availability (A) * Performance (P) * Quality (Q)                                         |

|    • Availability = Run Time / Planned Operating Time                                             |

|    • Performance  = (Total Count * Ideal Cycle Time) / Run Time                                   |

|    • Quality      = Good Count / Total Count                                                      |

+---------------------------------------------------------------------------------------------------+

| 2. RELIABILITY METRICS:                                                                           |

|    • Mean Time Between Failures (MTBF) = Total Operating Hours / Number of Failures               |

|    • Mean Time to Repair (MTTR)        = Total Downtime Hours / Number of Failures                |

|    • Failure Rate (Lambda)             = 1 / MTBF                                                 |

+---------------------------------------------------------------------------------------------------+

| 3. CAPACITY & BALANCING:                                                                          |

|    • Takt Time = Available Operating Time per Shift / Customer Demand per Shift                   |

|    • Scrap Rate % = (Defective Units / Total Units Produced) * 100                                |

+---------------------------------------------------------------------------------------------------+

```



---



### 3. Production Power BI DAX Measures



The following DAX code snippets represent enterprise-grade measures designed for a Power BI manufacturing dashboard:



```dax

-- 1. Total Planned Production Time in Minutes (Excludes scheduled meal breaks)

Planned Time (Min) = 

SUMX(

    dim_shifts,

    dim_shifts[shift_duration_hours] * 60 - dim_shifts[scheduled_break_minutes]

)



-- 2. Total Unplanned Breakdown Downtime

Unplanned Downtime (Min) = 

CALCULATE(

    SUM(fact_machine_downtime[duration_minutes]),

    dim_downtime_reason[is_planned_maintenance] = FALSE()

)



-- 3. Availability Ratio (A)

Availability = 

VAR _OperatingTime = [Planned Time (Min)] - [Unplanned Downtime (Min)]

RETURN

DIVIDE(_OperatingTime, [Planned Time (Min)], 0)



-- 4. Performance Ratio (P)

Performance = 

VAR _IdealOperatingTime = 

    SUMX(

        fact_production,

        fact_production[parts_produced] * RELATED(dim_products[ideal_cycle_time_sec])

    ) / 60

VAR _ActualOperatingTime = [Planned Time (Min)] - [Unplanned Downtime (Min)]

RETURN

DIVIDE(_IdealOperatingTime, _ActualOperatingTime, 0)



-- 5. Quality Ratio (Q)

Quality = 

VAR _GoodParts = SUM(fact_production[parts_produced]) - SUM(fact_production[scrap_units])

RETURN

DIVIDE(_GoodParts, SUM(fact_production[parts_produced]), 1.0)



-- 6. Overall Equipment Effectiveness (OEE)

OEE = [Availability] * [Performance] * [Quality]



-- 7. Mean Time Between Failures (MTBF in Hours)

MTBF (Hours) = 

VAR _TotalRunHours = ([Planned Time (Min)] - [Unplanned Downtime (Min)]) / 60

VAR _FailureCount = COUNTROWS(fact_machine_downtime)

RETURN

DIVIDE(_TotalRunHours, _FailureCount, BLANK())



-- 8. Mean Time To Repair (MTTR in Minutes)

MTTR (Min) = 

VAR _TotalDowntimeMin = SUM(fact_machine_downtime[duration_minutes])

VAR _FailureCount = COUNTROWS(fact_machine_downtime)

RETURN

DIVIDE(_TotalDowntimeMin, _FailureCount, BLANK())

```

