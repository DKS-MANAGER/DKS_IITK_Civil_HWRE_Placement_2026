# 04. Data Analyst: Practical Mastery of SQL, Python, Power BI & Excel

> **Focus:** Ready-to-execute code, complex window functions, automated data wrangling, and production BI measures.
> **Standard References:** Mode Analytics [CRS-005], PostgreSQL Docs [DOC-007], Microsoft Learn [CRS-006].

---

## 1. Advanced Analytical SQL Mastery

### 1.1 Gaps and Islands Problem
Identifying contiguous active streaks (islands) of daily activity:
```sql
WITH user_daily_log AS (
    SELECT DISTINCT user_id, activity_date
    FROM app_usage_logs
),
ranked_activity AS (
    SELECT 
        user_id,
        activity_date,
        activity_date - (ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY activity_date))::INTEGER AS island_group
    FROM user_daily_log
)
SELECT 
    user_id,
    island_group,
    MIN(activity_date) AS streak_start_date,
    MAX(activity_date) AS streak_end_date,
    COUNT(*) AS streak_duration_days
FROM ranked_activity
GROUP BY user_id, island_group
HAVING COUNT(*) >= 3
ORDER BY user_id, streak_start_date;
```

### 1.2 Rolling Window Aggregations
Compute 7-day rolling average revenue and customer count:
```sql
SELECT 
    order_date,
    daily_revenue,
    ROUND(AVG(daily_revenue) OVER (
        ORDER BY order_date 
        ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
    )::NUMERIC, 2) AS rolling_7d_avg_revenue,
    SUM(daily_revenue) OVER (
        PARTITION BY DATE_TRUNC('month', order_date)
        ORDER BY order_date
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS mtd_running_total_revenue
FROM daily_revenue_summary
ORDER BY order_date;
```

---

## 2. Python for Data Wrangling & Exploratory Data Analysis

### 2.1 Automated Data Quality & Hygiene Pipeline
```python
import pandas as pd
import numpy as np

def run_data_hygiene_audit(df: pd.DataFrame) -> pd.DataFrame:
    """
    Generates a structured data quality audit report across all DataFrame columns.
    """
    audit_records = []
    total_rows = len(df)
    
    for col in df.columns:
        null_count = df[col].isna().sum()
        null_pct = (null_count / total_rows) * 100
        unique_count = df[col].nunique()
        dtype = str(df[col].dtype)
        
        # Outlier detection for numeric columns
        outlier_count = 0
        if np.issubdtype(df[col].dtype, np.number):
            q1 = df[col].quantile(0.25)
            q3 = df[col].quantile(0.75)
            iqr = q3 - q1
            outlier_count = ((df[col] < (q1 - 1.5 * iqr)) | (df[col] > (q3 + 1.5 * iqr))).sum()
            
        audit_records.append({
            "column_name": col,
            "data_type": dtype,
            "null_count": null_count,
            "null_pct": round(null_pct, 2),
            "unique_values": unique_count,
            "iqr_outliers": outlier_count
        })
        
    return pd.DataFrame(audit_records)
```

---

## 3. Power BI & DAX Core Formulations

### 3.1 Understanding Filter Context & `CALCULATE`
- **Standard Measure:**
  ```dax
  Total Sales = SUM(fact_sales[gross_amount])
  ```
- **Time Intelligence:**
  ```dax
  Sales Same Period Last Year = 
  CALCULATE(
      [Total Sales],
      SAMEPERIODLASTYEAR(dim_date[date])
  )
  ```
- **Year-over-Year Growth:**
  ```dax
  YoY Sales Growth % = 
  DIVIDE(
      [Total Sales] - [Sales Same Period Last Year],
      [Sales Same Period Last Year],
      0
  )
  ```
- **Cumulative Year-to-Date (YTD):**
  ```dax
  Sales YTD = 
  TOTALYTD([Total Sales], dim_date[date])
  ```
