# Business Analytics: SQL Queries, Excel Modeling & Financial Syntax

> **Core Competency:** Extracting truth from enterprise databases (PostgreSQL, ClickHouse, BigQuery).

---

## 1. Core SQL Patterns for Founder's Office Associates

### 1.1 Customer Cohort Booking-to-Delivery Funnel Analysis
```sql
-- Track conversion drop-off across 30-day weekly cohorts
WITH funnel_stages AS (
    SELECT 
        DATE_TRUNC('week', b.booking_timestamp) AS cohort_week,
        b.booking_id,
        b.customer_id,
        b.city,
        b.variant,
        CASE WHEN f.financing_approved_at IS NOT NULL THEN 1 ELSE 0 END AS is_financed,
        CASE WHEN a.vehicle_allocated_at IS NOT NULL THEN 1 ELSE 0 END AS is_allocated,
        CASE WHEN d.delivery_completed_at IS NOT NULL THEN 1 ELSE 0 END AS is_delivered,
        EXTRACT(EPOCH FROM (d.delivery_completed_at - b.booking_timestamp))/86400.0 AS booking_to_delivery_days
    FROM bookings b
    LEFT JOIN financing f ON b.booking_id = f.booking_id
    LEFT JOIN allocations a ON b.booking_id = a.booking_id
    LEFT JOIN deliveries d ON b.booking_id = d.booking_id
    WHERE b.booking_timestamp >= CURRENT_DATE - INTERVAL '90 days'
)
SELECT 
    cohort_week,
    COUNT(booking_id) AS total_bookings,
    ROUND(100.0 * SUM(is_financed) / COUNT(booking_id), 1) AS financing_pct,
    ROUND(100.0 * SUM(is_allocated) / COUNT(booking_id), 1) AS allocation_pct,
    ROUND(100.0 * SUM(is_delivered) / COUNT(booking_id), 1) AS final_delivery_pct,
    ROUND(AVG(booking_to_delivery_days), 1) AS avg_turnaround_days
FROM funnel_stages
GROUP BY cohort_week
ORDER BY cohort_week DESC;
```

### 1.2 Service Center Backlog & MTTR Calculation
```sql
-- Identify service centers exceeding 48-hour Mean Time to Repair (MTTR)
SELECT 
    sc.service_center_id,
    sc.city,
    COUNT(t.ticket_id) AS total_tickets_opened,
    SUM(CASE WHEN t.status = 'OPEN' THEN 1 ELSE 0 END) AS active_backlog,
    ROUND(AVG(CASE WHEN t.status = 'CLOSED' 
                   THEN EXTRACT(EPOCH FROM (t.closed_at - t.opened_at))/3600.0 
                   ELSE NULL END), 1) AS avg_mttr_hours,
    ROUND(100.0 * SUM(CASE WHEN t.status = 'CLOSED' AND 
                   EXTRACT(EPOCH FROM (t.closed_at - t.opened_at))/3600.0 <= 48.0 
                   THEN 1 ELSE 0 END) / NULLIF(SUM(CASE WHEN t.status = 'CLOSED' THEN 1 ELSE 0 END), 0), 1) AS sla_adherence_pct
FROM service_tickets t
JOIN service_centers sc ON t.service_center_id = sc.service_center_id
WHERE t.opened_at >= CURRENT_DATE - INTERVAL '30 days'
GROUP BY sc.service_center_id, sc.city
HAVING AVG(CASE WHEN t.status = 'CLOSED' 
                THEN EXTRACT(EPOCH FROM (t.closed_at - t.opened_at))/3600.0 
                ELSE NULL END) > 48.0
ORDER BY active_backlog DESC;
```
