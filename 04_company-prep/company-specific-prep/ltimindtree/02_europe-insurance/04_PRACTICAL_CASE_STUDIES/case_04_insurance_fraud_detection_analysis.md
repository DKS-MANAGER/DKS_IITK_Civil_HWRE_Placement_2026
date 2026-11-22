# Practical Consulting Case 04: Insurance Fraud Detection Analytics

## Identification of Staged Accidents, Inflated Invoices, Anomaly Features, and SQL Queries



---



## 1. Problem Statement



A European commercial fleet insurer is losing an estimated €18 million annually to organized claims fraud, specifically **staged collisions ("Crash for Cash")** and collusive medical billing fraud networks.



LTIMindtree's Advanced Analytics practice has been engaged to build an anomaly detection engine and SQL-based auditing rules embedded into the claims FNOL stream.



---



## 2. Key Fraud Engineering Features & Indicators



1. **Velocity of Claims**: Multiple claims associated with the same vehicle VIN or driver identity within a 90-day window.

2. **Inception Proximity**: Policy incepted less than 10 days before a severe total loss claim.

3. **Provider Collinearity**: Multiple unrelated claimants all utilizing the exact same independent repair garage, towing company, and medical practitioner.

4. **Time of Accident**: Collisions occurring between 1:00 AM and 4:30 AM in secluded areas without police attendance.



---



## 3. Production SQL Fraud Investigation Script



```sql

-- Identify Suspicious Multi-Claim Vehicle Collusion Networks

WITH VehicleClaimHistory AS (

    SELECT 

        c.claim_id,

        c.claim_number,

        c.date_of_loss,

        c.report_date,

        p.policy_number,

        p.inception_date,

        c.paid_indemnity,

        -- Calculate days between policy inception and date of loss

        (c.date_of_loss - p.inception_date) AS days_inception_to_loss,

        -- Count how many claims this policyholder made in past 365 days

        COUNT(c.claim_id) OVER(

            PARTITION BY p.policyholder_id 

            ORDER BY c.date_of_loss 

            RANGE BETWEEN INTERVAL '365' DAY PRECEDING AND CURRENT ROW

        ) AS claims_in_past_year

    FROM 

        claim c

    JOIN 

        policy p ON c.policy_id = p.policy_id

)

SELECT 

    claim_number,

    policy_number,

    date_of_loss,

    days_inception_to_loss,

    claims_in_past_year,

    paid_indemnity,

    CASE 

        WHEN days_inception_to_loss <= 7 AND claims_in_past_year >= 2 THEN 'CRITICAL: High Inception Fraud Alert'

        WHEN claims_in_past_year >= 3 THEN 'HIGH: Frequent Claimant Anomaly'

        ELSE 'STANDARD'

    END AS fraud_triage_priority

FROM 

    VehicleClaimHistory

WHERE 

    days_inception_to_loss <= 14 OR claims_in_past_year >= 2

ORDER BY 

    claims_in_past_year DESC, days_inception_to_loss ASC;

```

