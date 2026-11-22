# Practical Consulting Case 06: Claims Leakage & Aging SQL Investigation

## Root-Cause Analysis into Claims Processing Bottlenecks and Unallocated Loss Adjustment Expenses



---



## 1. Consulting Challenge



A European health and casualty insurer discovered an alarming 6.5% increase in claims administrative leakage over the preceding four quarters. Adjuster caseloads were unbalanced, leading to missed statutory settlement deadlines and statutory late-payment penalty interest.



LTIMindtree was tasked with running an in-depth forensic SQL investigation on the claims operational data to pinpoint processing delays.



---



## 2. Production SQL Investigation Script



```sql

-- Comprehensive Claims Leakage & Delay Penalty Audit

WITH ClaimCycleMetrics AS (

    SELECT 

        c.claim_id,

        c.claim_number,

        p.line_of_business,

        c.report_date,

        MAX(cp.payment_date) AS final_settlement_date,

        -- Calculate cycle time from FNOL to final payment

        (MAX(cp.payment_date) - c.report_date) AS total_cycle_days,

        SUM(cp.payment_amount) AS total_settlement_amount,

        c.paid_lae AS legal_and_adjuster_expenses,

        -- Calculate LAE as percentage of total claim cost

        ROUND((c.paid_lae / NULLIF(SUM(cp.payment_amount) + c.paid_lae, 0)) * 100, 2) AS lae_leakage_pct

    FROM 

        claim c

    JOIN 

        policy p ON c.policy_id = p.policy_id

    JOIN 

        claim_payment cp ON c.claim_id = cp.claim_id

    WHERE 

        c.claim_status = 'Closed'

    GROUP BY 

        c.claim_id, c.claim_number, p.line_of_business, c.report_date, c.paid_lae

)

SELECT 

    line_of_business,

    COUNT(claim_id) AS closed_claims_count,

    ROUND(AVG(total_cycle_days), 1) AS avg_cycle_time_days,

    ROUND(AVG(lae_leakage_pct), 2) AS avg_lae_leakage_pct,

    COUNT(CASE WHEN total_cycle_days > 60 THEN 1 END) AS claims_breaching_sla,

    ROUND(

        (COUNT(CASE WHEN total_cycle_days > 60 THEN 1 END)::DECIMAL / COUNT(claim_id)) * 100, 2

    ) AS sla_breach_rate_pct

FROM 

    ClaimCycleMetrics

GROUP BY 

    line_of_business

ORDER BY 

    sla_breach_rate_pct DESC;

```

