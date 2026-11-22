# SQL & Data Interpretation Challenge Bank: Insurance Analytics
## 15 Comprehensive Financial, Claims & Underwriting Practical Challenges

---

### Challenge 01 (SQL): Combined Ratio by Line of Business
- **Business Context**: The Combined Ratio is the key profitability metric in Property & Casualty insurance.
- **Problem Statement**: Write a SQL query to calculate Loss Ratio, Expense Ratio, and Combined Ratio by Line of Business for calendar year 2025. Flag lines operating at an underwriting loss (Combined Ratio > 100%).
- **SQL Solution**:
```sql
WITH loss_summary AS (
    SELECT
        line_of_business_id,
        SUM(paid_claims + case_reserves + alae_expenses) AS total_incurred_losses
    FROM claims_financials
    WHERE transaction_year = 2025
    GROUP BY line_of_business_id
),
premium_summary AS (
    SELECT
        line_of_business_id,
        SUM(net_earned_premium) AS total_earned_premium,
        SUM(net_written_premium) AS total_written_premium,
        SUM(underwriting_expenses + commission_expenses) AS total_expenses
    FROM premium_financials
    WHERE transaction_year = 2025
    GROUP BY line_of_business_id
)
SELECT
    lob.lob_name,
    p.total_earned_premium,
    l.total_incurred_losses,
    ROUND(100.0 * l.total_incurred_losses / NULLIF(p.total_earned_premium, 0), 2) AS loss_ratio_pct,
    ROUND(100.0 * p.total_expenses / NULLIF(p.total_written_premium, 0), 2) AS expense_ratio_pct,
    ROUND(
        (100.0 * l.total_incurred_losses / NULLIF(p.total_earned_premium, 0)) +
        (100.0 * p.total_expenses / NULLIF(p.total_written_premium, 0)), 
        2
    ) AS combined_ratio_pct,
    CASE
        WHEN (100.0 * l.total_incurred_losses / NULLIF(p.total_earned_premium, 0)) +
             (100.0 * p.total_expenses / NULLIF(p.total_written_premium, 0)) > 100.0 
        THEN 'UNDERWRITING_LOSS'
        ELSE 'UNDERWRITING_PROFIT'
    END AS profitability_status
FROM line_of_business lob
JOIN premium_summary p ON lob.id = p.line_of_business_id
LEFT JOIN loss_summary l ON lob.id = l.line_of_business_id
ORDER BY combined_ratio_pct DESC;
```

---

### Challenge 02 (SQL): Claims Aging Cohort and Reserve Liability Analysis
- **Problem Statement**: Claims adjusters need to monitor open claims by aging buckets (0-30 days, 31-60 days, 61-90 days, 91-180 days, 180+ days) to measure settlement velocity and outstanding case reserves.
- **SQL Solution**:
```sql
SELECT
    CASE
        WHEN CURRENT_DATE - date_of_loss <= 30 THEN '1. 00-30 Days'
        WHEN CURRENT_DATE - date_of_loss <= 60 THEN '2. 31-60 Days'
        WHEN CURRENT_DATE - date_of_loss <= 90 THEN '3. 61-90 Days'
        WHEN CURRENT_DATE - date_of_loss <= 180 THEN '4. 91-180 Days'
        ELSE '5. 180+ Days (Aged)'
    END AS aging_cohort,
    COUNT(claim_id) AS open_claims_count,
    SUM(outstanding_case_reserve) AS total_reserve_liability,
    ROUND(AVG(outstanding_case_reserve), 2) AS avg_reserve_per_claim,
    ROUND(AVG(CURRENT_DATE - date_of_loss), 1) AS avg_days_open
FROM claims_master
WHERE claim_status = 'OPEN'
GROUP BY 1
ORDER BY 1;
```

---

### Challenge 03 (SQL): Claims Leakage Identification (Payments Exceeding Coverage Limits)
- **Problem Statement**: Identify all claim settlements where the total cumulative paid indemnity exceeded the policy coverage limit, calculating total leakage dollars.
- **SQL Solution**:
```sql
SELECT
    c.claim_id,
    c.policy_number,
    p.coverage_limit,
    SUM(c.paid_amount) AS total_indemnity_paid,
    SUM(c.paid_amount) - p.coverage_limit AS leakage_amount,
    c.adjuster_id,
    c.settlement_date
FROM claims_payments c
JOIN policies p ON c.policy_number = p.policy_number
WHERE c.payment_type = 'INDEMNITY'
GROUP BY c.claim_id, c.policy_number, p.coverage_limit, c.adjuster_id, c.settlement_date
HAVING SUM(c.paid_amount) > p.coverage_limit
ORDER BY leakage_amount DESC;
```

---

### Challenge 04 (SQL): Policy Lapse and Renewal Retention Rate by Sales Channel
- **Problem Statement**: Analyze policy renewal retention rate across distribution channels (Direct Web, Independent Broker, Bancassurance, Tied Agent).
- **Formula**: $\text{Retention Rate} = \frac{\text{Policies Renewed}}{\text{Policies Up for Renewal}} \times 100\%$
- **SQL Solution**:
```sql
SELECT
    channel_name,
    COUNT(policy_id) AS policies_up_for_renewal,
    COUNT(CASE WHEN renewal_status = 'RENEWED' THEN 1 END) AS policies_renewed,
    COUNT(CASE WHEN renewal_status = 'LAPSED' THEN 1 END) AS policies_lapsed,
    ROUND(
        100.0 * COUNT(CASE WHEN renewal_status = 'RENEWED' THEN 1 END) / 
        NULLIF(COUNT(policy_id), 0), 
        2
    ) AS renewal_retention_rate_pct
FROM policy_renewal_register
WHERE expiration_date >= CURRENT_DATE - INTERVAL '1 year'
GROUP BY channel_name
ORDER BY renewal_retention_rate_pct DESC;
```

---

### Challenge 05 (SQL): Commercial Property Concentration in Flood Hazard Zones
- **Problem Statement**: Risk managers need to identify geographical accumulation of Total Insured Value (TIV) located within high-hazard flood zones (Zone A / Zone V) to purchase catastrophic reinsurance.
- **SQL Solution**:
```sql
SELECT
    p.flood_hazard_zone,
    COUNT(p.policy_id) AS insured_properties_count,
    SUM(p.building_tiv + p.contents_tiv) AS total_insured_value,
    ROUND(AVG(p.annual_premium), 2) AS avg_annual_premium,
    ROUND(
        100.0 * SUM(p.building_tiv + p.contents_tiv) / 
        SUM(SUM(p.building_tiv + p.contents_tiv)) OVER (), 
        2
    ) AS pct_of_portfolio_tiv
FROM insured_properties p
WHERE p.policy_status = 'IN_FORCE'
GROUP BY p.flood_hazard_zone
ORDER BY total_insured_value DESC;
```

---

### Challenge 06 (SQL): Insurance Fraud Ring Detection (Shared Bank Accounts Across Unrelated Claims)
- **Problem Statement**: Identify suspicious fraud rings where identical bank account IBANs or mobile phone numbers are utilized across multiple distinct claimants and accident dates.
- **SQL Solution**:
```sql
WITH suspicious_bank_accounts AS (
    SELECT
        settlement_iban,
        COUNT(DISTINCT claimant_ssn) AS distinct_claimants,
        COUNT(DISTINCT claim_id) AS distinct_claims,
        SUM(paid_amount) AS total_paid_out
    FROM claims_payout_records
    WHERE settlement_date >= CURRENT_DATE - INTERVAL '2 years'
    GROUP BY settlement_iban
    HAVING COUNT(DISTINCT claimant_ssn) > 1
)
SELECT
    s.settlement_iban,
    s.distinct_claimants,
    s.distinct_claims,
    s.total_paid_out,
    STRING_AGG(DISTINCT c.claimant_name, '; ') AS claimant_names
FROM suspicious_bank_accounts s
JOIN claims_payout_records c ON s.settlement_iban = c.settlement_iban
GROUP BY s.settlement_iban, s.distinct_claimants, s.distinct_claims, s.total_paid_out
ORDER BY s.distinct_claimants DESC, s.total_paid_out DESC;
```

---

### Challenge 07 (SQL): Calculating Monthly Earned Premium Pro-Rata Accruals
- **Problem Statement**: For policies with annual terms, compute earned premium recognized in the month of March 2025 using the 365-day pro-rata method.
- **SQL Solution**:
```sql
SELECT
    policy_number,
    effective_date,
    expiration_date,
    annual_written_premium,
    -- Determine active days in March 2025 (2025-03-01 to 2025-03-31)
    GREATEST(0, 
        LEAST(expiration_date, DATE '2025-03-31') - 
        GREATEST(effective_date, DATE '2025-03-01') + 1
    ) AS days_exposed_in_march,
    ROUND(
        annual_written_premium * (
            GREATEST(0, 
                LEAST(expiration_date, DATE '2025-03-31') - 
                GREATEST(effective_date, DATE '2025-03-01') + 1
            )::NUMERIC / 365.0
        ), 
        2
    ) AS earned_premium_march_2025
FROM policies
WHERE effective_date <= DATE '2025-03-31'
  AND expiration_date >= DATE '2025-03-01';
```

---

### Challenge 08 (SQL): Subrogation Recovery Success Rate and Net Claim Cost
- **Problem Statement**: For motor claims flagged with third-party liability, calculate subrogation demands sent, subrogation cash recovered, recovery percentage, and net paid loss.
- **SQL Solution**:
```sql
SELECT
    c.line_of_business,
    COUNT(c.claim_id) AS total_subrogation_files,
    SUM(c.paid_indemnity) AS gross_paid_indemnity,
    SUM(s.demand_amount) AS total_demands_sent,
    SUM(s.recovered_amount) AS total_cash_recovered,
    ROUND(100.0 * SUM(s.recovered_amount) / NULLIF(SUM(s.demand_amount), 0), 2) AS recovery_success_rate_pct,
    SUM(c.paid_indemnity) - COALESCE(SUM(s.recovered_amount), 0) AS net_claim_indemnity_cost
FROM claims_master c
JOIN subrogation_files s ON c.claim_id = s.claim_id
WHERE c.accident_date >= CURRENT_DATE - INTERVAL '1 year'
GROUP BY c.line_of_business;
```

---

### Challenge 09 (SQL): Top Loss-Producing Commercial Policyholders & Risk Tiering
- **Problem Statement**: Rank commercial property accounts into 4 quartiles based on their 3-year loss ratio using `NTILE(4)`.
- **SQL Solution**:
```sql
WITH account_metrics AS (
    SELECT
        account_id,
        account_name,
        SUM(earned_premium_3yr) AS total_premium,
        SUM(incurred_losses_3yr) AS total_losses,
        ROUND(100.0 * SUM(incurred_losses_3yr) / NULLIF(SUM(earned_premium_3yr), 0), 2) AS loss_ratio_pct
    FROM commercial_accounts_summary
    GROUP BY account_id, account_name
)
SELECT
    account_id,
    account_name,
    total_premium,
    total_losses,
    loss_ratio_pct,
    NTILE(4) OVER (ORDER BY loss_ratio_pct DESC) AS risk_tier_quartile
FROM account_metrics
ORDER BY loss_ratio_pct DESC;
```

---

### Challenge 10 (SQL): Calculating Actuarial Link Ratios on Loss Development Triangles
- **Problem Statement**: Calculate the age-to-age development factor (Link Ratio $f_{12 \to 24}$) between 12-month and 24-month cumulative incurred losses for accident years 2021 to 2023.
- **SQL Solution**:
```sql
WITH triangle_data AS (
    SELECT
        accident_year,
        SUM(CASE WHEN development_month = 12 THEN cumulative_incurred ELSE 0 END) AS dev_12_loss,
        SUM(CASE WHEN development_month = 24 THEN cumulative_incurred ELSE 0 END) AS dev_24_loss
    FROM claims_development_triangle
    WHERE accident_year BETWEEN 2021 AND 2023
    GROUP BY accident_year
)
SELECT
    accident_year,
    dev_12_loss,
    dev_24_loss,
    ROUND(dev_24_loss / NULLIF(dev_12_loss, 0), 4) AS individual_link_ratio_12_to_24,
    ROUND(
        SUM(dev_24_loss) OVER () / NULLIF(SUM(dev_12_loss) OVER (), 0), 
        4
    ) AS weighted_average_factor_12_to_24
FROM triangle_data;
```

---

### Challenge 11 (SQL): Straight-Through Processing (STP) Eligibility Screening Query
- **Problem Statement**: Author a query to screen newly reported motor claims for automated STP payout qualification based on strict business criteria: claim under €1,500, zero bodily injury, policy active at date of loss, fraud score < 5, and partner repair network invoice.
- **SQL Solution**:
```sql
SELECT
    c.claim_id,
    c.policy_number,
    c.estimated_damage_amount,
    c.fraud_risk_score,
    c.has_bodily_injury,
    c.is_preferred_network_repair,
    CASE
        WHEN c.estimated_damage_amount <= 1500.00
         AND c.has_bodily_injury = FALSE
         AND c.fraud_risk_score < 5
         AND c.is_preferred_network_repair = TRUE
         AND p.policy_status = 'ACTIVE'
         AND c.date_of_loss BETWEEN p.effective_date AND p.expiration_date
        THEN 'ELIGIBLE_FOR_STP_AUTO_PAY'
        ELSE 'ROUTE_TO_ADJUSTER_MANUAL_REVIEW'
    END AS stp_triage_decision
FROM incoming_fnol_claims c
JOIN policies p ON c.policy_number = p.policy_number
WHERE c.evaluation_status = 'PENDING_TRIAGE';
```

---

### Challenge 12 (Data Interpretation): Analyzing Catastrophe Flood Loss Exceedance Probability (AEP)
- **Problem Statement**: An insurer's portfolio risk report shows the following Return Periods and Estimated Losses:
  - 10-Year Return Period (10% AEP): €5,000,000 loss
  - 50-Year Return Period (2% AEP): €25,000,000 loss
  - 100-Year Return Period (1% AEP): €65,000,000 loss
  - 200-Year Return Period (0.5% AEP): €120,000,000 loss
- **Analysis Questions**:
  1. What is the Solvency II Pillar 1 1-in-200 year Probable Maximum Loss (PML)?
  2. If the insurer purchases an Excess of Loss (XOL) reinsurance treaty of "€100M xs €20M", what is the insurer's net retention loss in a 1-in-200-year flood event?
- **Solution & Business Rationale**:
  1. The 1-in-200 year PML (0.5% Annual Exceedance Probability) is **€120,000,000**. Under Solvency II, the carrier must hold capital or reinsurance sufficient to absorb this 99.5% Value-at-Risk scenario.
  2. Treaty structure "€100M xs €20M":
     - Attachment point (Primary retention): €20,000,000.
     - Reinsurance capacity: €100,000,000 (covers losses from €20M up to €120M).
     - At €120,000,000 total loss: Reinsurer pays €100,000,000; Primary insurer pays **€20,000,000 net retention**.

---

### Challenge 13 (SQL): Motor Telematics Driver Risk Scoring & Tier Segmentation
- **Problem Statement**: Query telematics trip logs to compute driver safety scores based on hard-braking events per 100 km and segment drivers into Premium Discount Tiers.
- **SQL Solution**:
```sql
WITH driver_telematics AS (
    SELECT
        policyholder_id,
        SUM(trip_distance_km) AS total_distance_km,
        SUM(hard_braking_events) AS total_hard_brakes,
        SUM(speeding_minutes) AS total_speeding_min,
        ROUND(
            (SUM(hard_braking_events)::NUMERIC / NULLIF(SUM(trip_distance_km), 0)) * 100.0, 
            2
        ) AS hard_brakes_per_100km
    FROM telematics_trip_logs
    WHERE trip_date >= CURRENT_DATE - INTERVAL '90 days'
    GROUP BY policyholder_id
    HAVING SUM(trip_distance_km) >= 500
)
SELECT
    policyholder_id,
    total_distance_km,
    hard_brakes_per_100km,
    CASE
        WHEN hard_brakes_per_100km <= 1.0 THEN 'TIER_1_EXCELLENT_20PCT_DISCOUNT'
        WHEN hard_brakes_per_100km <= 2.5 THEN 'TIER_2_GOOD_10PCT_DISCOUNT'
        WHEN hard_brakes_per_100km <= 5.0 THEN 'TIER_3_STANDARD_BASE_RATE'
        ELSE 'TIER_4_HIGH_RISK_SURCHARGE'
    END AS telematics_rating_tier
FROM driver_telematics
ORDER BY hard_brakes_per_100km;
```

---

### Challenge 14 (SQL): Mid-Term Endorsement Pro-Rata Additional Premium Calculation
- **Problem Statement**: When an endorsement is bound mid-term (e.g., adding an endorsement that increases annual premium by €400), calculate the exact pro-rata additional premium owed from the endorsement effective date to the original expiration date.
- **SQL Solution**:
```sql
SELECT
    endorsement_id,
    policy_number,
    endorsement_effective_date,
    policy_expiration_date,
    annual_rate_delta,
    (policy_expiration_date - endorsement_effective_date) AS unexpired_days,
    (policy_expiration_date - policy_effective_date) AS total_term_days,
    ROUND(
        annual_rate_delta * (
            (policy_expiration_date - endorsement_effective_date)::NUMERIC / 
            NULLIF(policy_expiration_date - policy_effective_date, 0)
        ), 
        2
    ) AS prorated_additional_premium_due
FROM policy_endorsements
WHERE endorsement_status = 'BOUND'
  AND endorsement_effective_date >= CURRENT_DATE - INTERVAL '30 days';
```

---

### Challenge 15 (Data Interpretation & SQL): Solvency II Pillar 1 Capital Adequacy Ratio
- **Problem Statement**: Calculate the Solvency Capital Requirement (SCR) coverage ratio for an insurer and evaluate compliance against regulatory intervention thresholds.
- **Formula**: $\text{SCR Coverage Ratio} = \frac{\text{Eligible Own Funds (EOF)}}{\text{Solvency Capital Requirement (SCR)}} \times 100\%$
- **Regulatory Thresholds**:
  - $> 100\%$: Solvent and fully compliant.
  - $80\% - 100\%$: Regulatory recovery plan required.
  - $< 80\%$ (or below MCR): Supervisory takeover or license withdrawal.
- **SQL Solution**:
```sql
SELECT
    entity_name,
    financial_year,
    eligible_own_funds_eur,
    solvency_capital_requirement_eur,
    minimum_capital_requirement_eur,
    ROUND(100.0 * eligible_own_funds_eur / NULLIF(solvency_capital_requirement_eur, 0), 2) AS scr_coverage_ratio_pct,
    ROUND(100.0 * eligible_own_funds_eur / NULLIF(minimum_capital_requirement_eur, 0), 2) AS mcr_coverage_ratio_pct,
    CASE
        WHEN (100.0 * eligible_own_funds_eur / NULLIF(solvency_capital_requirement_eur, 0)) >= 130.0 THEN 'HEALTHY_BUFFER'
        WHEN (100.0 * eligible_own_funds_eur / NULLIF(solvency_capital_requirement_eur, 0)) >= 100.0 THEN 'COMPLIANT_ADEQUATE'
        WHEN (100.0 * eligible_own_funds_eur / NULLIF(solvency_capital_requirement_eur, 0)) >= 80.0  THEN 'REGULATORY_ALERT_RECOVERY_PLAN'
        ELSE 'SUPERVISORY_INTERVENTION'
    END AS solvency_compliance_status
FROM solvency_regulatory_filings
ORDER BY financial_year DESC, scr_coverage_ratio_pct;
```
