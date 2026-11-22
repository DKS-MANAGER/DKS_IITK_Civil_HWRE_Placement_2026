# 03. Data Analyst: Relational Architecture, Dimensional Modeling & Data Hygiene

> **Focus:** Relational database normalization, Kimball dimensional modeling, slowly changing dimensions, data quality dimensions, and automated reconciliation.
> **Standard References:** Silberschatz et al. [SRC-009], Kimball & Ross [SRC-010], PostgreSQL Docs [DOC-007].

---

## 1. Relational Database Architecture & Normalization

### 1.1 Relational Normal Forms
- **First Normal Form (1NF):** Each column contains atomic (indivisible) values; no repeating groups or arrays. Every table has a designated primary key.
- **Second Normal Form (2NF):** Satisfies 1NF, and all non-key attributes are fully functionally dependent on the entire primary key (eliminates partial key dependencies in composite keys).
- **Third Normal Form (3NF):** Satisfies 2NF, and no non-key attribute is transitively dependent on the primary key ($X \to Y$ and $Y \to Z$).
- **Boyce-Codd Normal Form (BCNF):** For every functional dependency $X \to Y$, $X$ must be a superkey.

### 1.2 OLTP vs OLAP Paradigms
| Architectural Dimension | OLTP (Online Transaction Processing) | OLAP (Online Analytical Processing) |
| :--- | :--- | :--- |
| **Primary Workload** | High-concurrency reads/writes (e.g., e-commerce orders) | Complex analytical aggregations, scans, multi-year reporting |
| **Data Schema** | Highly normalized (3NF / BCNF) to eliminate write anomalies | Denormalized dimensional schemas (Star, Snowflake) |
| **Query Pattern** | Simple lookups by Primary Key (`WHERE order_id = ?`) | Multi-table joins, wide window functions, group-bys |
| **Storage Paradigm** | Row-oriented storage (PostgreSQL, MySQL) | Columnar storage (Snowflake, BigQuery, Redshift, ClickHouse) |

---

## 2. Kimball Dimensional Modeling Architecture

### 2.1 Fact Tables vs Dimension Tables
- **Fact Tables:** Contain numerical measurements/metrics resulting from a business process event. Characterized by foreign keys referencing dimensions and additive numeric facts (e.g., `fact_orders`: `order_id`, `customer_key`, `product_key`, `order_date_key`, `quantity`, `gross_revenue`, `discount_amount`).
  - **Fact Table Types:**
    1. *Transaction Fact Tables:* One row per event occurrence (e.g., order placed, card swipe).
    2. *Periodic Snapshot Fact Tables:* Captures state at predetermined time intervals (e.g., end-of-month bank account balance).
    3. *Accumulating Snapshot Fact Tables:* Tracks milestone workflow steps from start to finish (e.g., order received -> packed -> shipped -> delivered).
- **Dimension Tables:** Contain descriptive attributes providing business context ("who, what, where, when"). Characterized by primary surrogate keys and wide categorical text attributes (e.g., `dim_customer`: `customer_key`, `customer_id`, `name`, `segment`, `city`, `state`, `country`).

### 2.2 Star Schema vs Snowflake Schema
- **Star Schema:** Dimension tables are completely denormalized directly connected to the central fact table. Maximizes query performance and simplifies BI tool modeling.
- **Snowflake Schema:** Dimension tables are partially normalized into sub-dimensions (e.g., `dim_product` references `dim_subcategory` which references `dim_category`). Saves storage but introduces extra join overhead.

### 2.3 Slowly Changing Dimensions (SCD)
How dimensional attribute changes over time are handled:
- **SCD Type 0 (Fixed):** Attribute never changes (e.g., Date of Birth).
- **SCD Type 1 (Overwrite):** Update existing row in place. Previous historical context is lost.
- **SCD Type 2 (Add New Row):** Insert a new record with updated values, maintaining `effective_start_date`, `effective_end_date`, and `is_current` boolean flag. Preserves historical accuracy for past transactions!
- **SCD Type 3 (Add New Column):** Add a column for `current_value` and `previous_value`.

---

## 3. Data Hygiene, Quality Dimensions & Automated Reconciliation

### 3.1 The Six Universal Data Quality Dimensions
1. **Accuracy:** Does the data reflect real-world truth? (e.g., valid GPS coordinates, verified shipping addresses).
2. **Completeness:** Are required mandatory fields present? (e.g., `user_id` is never null in transaction logs).
3. **Consistency:** Is data uniform across multiple systems? (e.g., revenue in Salesforce matches Stripe payments).
4. **Timeliness (Freshness):** Is data updated within SLA intervals? (e.g., ETL latency under 15 minutes).
5. **Validity:** Do values conform to syntax rules, data types, and business ranges? (e.g., age > 0 and < 120).
6. **Uniqueness:** Are records deduplicated? (e.g., zero duplicate transactions for the same order).

### 3.2 Automated SQL Reconciliation Script
```sql
-- Reconciliation Suite: Ensure Daily Fact Table Matches Source Ledger
WITH source_summary AS (
    SELECT 
        DATE(transaction_timestamp) AS txn_date,
        COUNT(*) AS source_txns,
        SUM(amount) AS source_revenue
    FROM raw_payment_gateways
    WHERE transaction_timestamp >= CURRENT_DATE - INTERVAL '7 days'
    GROUP BY DATE(transaction_timestamp)
),
warehouse_summary AS (
    SELECT 
        dim_date.calendar_date AS txn_date,
        COUNT(*) AS dwh_txns,
        SUM(fact.gross_amount) AS dwh_revenue
    FROM fact_transactions fact
    JOIN dim_date ON fact.date_key = dim_date.date_key
    WHERE dim_date.calendar_date >= CURRENT_DATE - INTERVAL '7 days'
    GROUP BY dim_date.calendar_date
)
SELECT 
    s.txn_date,
    s.source_txns,
    w.dwh_txns,
    (w.dwh_txns - s.source_txns) AS txn_count_discrepancy,
    s.source_revenue,
    w.dwh_revenue,
    ROUND((w.dwh_revenue - s.source_revenue)::NUMERIC, 2) AS revenue_discrepancy,
    CASE 
        WHEN ABS(w.dwh_revenue - s.source_revenue) < 0.01 AND w.dwh_txns = s.source_txns THEN 'RECONCILED'
        ELSE 'ALERT_DISCREPANCY'
    END AS reconciliation_status
FROM source_summary s
FULL OUTER JOIN warehouse_summary w ON s.txn_date = w.txn_date
ORDER BY s.txn_date DESC;
```
