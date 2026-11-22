# 15 Practical Insurance SQL & Data Interpretation Challenges
## Production Data Scenarios, Analytical Problems, SQL Solutions, and Result Interpretations

---

## Data Schema Reference
All challenges operate on the core schema: `policyholder`, `policy`, `claim`, `claim_payment`, and `coverage`.

---

### Challenge 1: Monthly Loss Ratio Trend
**Problem**: Calculate the earned premium, incurred losses, and Loss Ratio percentage grouped by calendar month for the year 2025.

```sql
SELECT 
    TO_CHAR(p.inception_date, 'YYYY-MM') AS policy_month,
    SUM(p.net_earned_premium) AS monthly_earned_premium,
    COALESCE(SUM(c.paid_indemnity + c.paid_lae + c.current_reserve), 0) AS monthly_incurred_loss,
    ROUND(
        (COALESCE(SUM(c.paid_indemnity + c.paid_lae + c.current_reserve), 0) / 
        NULLIF(SUM(p.net_earned_premium), 0)) * 100, 2
    ) AS monthly_loss_ratio
FROM 
    policy p
LEFT JOIN 
    claim c ON p.policy_id = c.policy_id 
    AND EXTRACT(YEAR FROM c.date_of_loss) = 2025
WHERE 
    EXTRACT(YEAR FROM p.inception_date) = 2025
GROUP BY 
    TO_CHAR(p.inception_date, 'YYYY-MM')
ORDER BY 
    policy_month ASC;
```

---

### Challenge 2: Identification of Policyholders with Zero Claims (Profitable Segment)
**Problem**: Write a query to find all active policyholders who have maintained coverage for over 3 years without filing a single claim, along with their cumulative gross written premium.

```sql
SELECT 
    ph.policyholder_id,
    ph.first_name || ' ' || ph.last_name AS customer_name,
    COUNT(DISTINCT p.policy_id) AS total_policies_held,
    SUM(p.gross_written_premium) AS total_premiums_paid
FROM 
    policyholder ph
JOIN 
    policy p ON ph.policyholder_id = p.policyholder_id
LEFT JOIN 
    claim c ON p.policy_id = c.policy_id
WHERE 
    p.inception_date <= CURRENT_DATE - INTERVAL '3' YEAR
    AND c.claim_id IS NULL
GROUP BY 
    ph.policyholder_id, ph.first_name, ph.last_name
ORDER BY 
    total_premiums_paid DESC;
```

---

### Challenge 3: Claim Frequency vs Severity by Vehicle Category
**Problem**: In an auto insurance book, compute the claim frequency (Claims per 1,000 Policies) and average claim severity across vehicle risk categories.

```sql
WITH ExposureMetrics AS (
    SELECT 
        p.line_of_business,
        COUNT(DISTINCT p.policy_id) AS exposure_count,
        COUNT(DISTINCT c.claim_id) AS total_claims_count,
        SUM(c.paid_indemnity + c.current_reserve) AS total_loss_cost
    FROM 
        policy p
    LEFT JOIN 
        claim c ON p.policy_id = c.policy_id
    GROUP BY 
        p.line_of_business
)
SELECT 
    line_of_business,
    exposure_count,
    total_claims_count,
    ROUND((total_claims_count::DECIMAL / NULLIF(exposure_count, 0)) * 1000, 2) AS frequency_per_1000,
    ROUND((total_loss_cost / NULLIF(total_claims_count, 0)), 2) AS avg_severity_amount
FROM 
    ExposureMetrics;
```
