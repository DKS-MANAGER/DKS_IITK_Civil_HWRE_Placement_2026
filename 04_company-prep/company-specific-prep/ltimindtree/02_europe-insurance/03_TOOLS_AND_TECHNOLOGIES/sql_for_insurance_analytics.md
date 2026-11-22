# SQL for Insurance Analytics & Core Data Modeling

## Relational Insurance Schema, Loss Ratio Computation, Claims Aging Windows, and Fraud Analytics



---



## 1. Enterprise Insurance Relational Data Model



In core platforms like Guidewire PolicyCenter and ClaimCenter, relational databases underpin every transaction. Below is a production-grade relational schema representing core insurance entities:



```

+--------------------+        +--------------------+        +--------------------+

|    POLICYHOLDER    |        |       POLICY       |        |      COVERAGE      |

+--------------------+        +--------------------+        +--------------------+

| policyholder_id PK |<-----\| policy_id       PK |<-----\| coverage_id     PK |

| first_name         |        | policy_number   UQ |        | policy_id       FK |

| last_name          |        | policyholder_id FK |        | coverage_type      |

| date_of_birth      |        | line_of_business   |        | coverage_limit     |

| postal_code        |        | inception_date     |        | deductible_amount  |

| credit_score       |        | expiry_date        |        | coverage_premium   |

+--------------------+        | policy_status      |        +--------------------+

                              | gross_premium      |

                              +--------------------+

                                      |

                                      | 1:N

                                      v

+--------------------+        +--------------------+        +--------------------+

|  CLAIM_PAYMENT     |        |       CLAIM        |        |    RECOVERY_LOG    |

+--------------------+        +--------------------+        +--------------------+

| payment_id      PK |        | claim_id        PK |        | recovery_id     PK |

| claim_id        FK |------->| claim_number    UQ |<-------| claim_id        FK |

| payment_date       |        | policy_id       FK |        | recovery_type      |

| payment_amount     |        | date_of_loss       |        | recovery_amount    |

| payment_type       |        | report_date        |        | recovery_date      |

| payment_status     |        | claim_status       |        +--------------------+

+--------------------+        | initial_reserve    |

                              | paid_indemnity     |

                              | paid_lae           |

                              +--------------------+

```



---



## 2. Production SQL Script: Schema DDL & Seed Data



```sql

-- Create Core Insurance Tables

CREATE TABLE policyholder (

    policyholder_id INT PRIMARY KEY,

    first_name VARCHAR(50),

    last_name VARCHAR(50),

    postal_code VARCHAR(10),

    credit_score INT

);



CREATE TABLE policy (

    policy_id INT PRIMARY KEY,

    policy_number VARCHAR(20) UNIQUE,

    policyholder_id INT REFERENCES policyholder(policyholder_id),

    line_of_business VARCHAR(30), -- 'Personal Auto', 'Commercial Property', 'Homeowners'

    inception_date DATE,

    expiry_date DATE,

    policy_status VARCHAR(20),     -- 'Active', 'Expired', 'Cancelled'

    gross_written_premium DECIMAL(12, 2),

    net_earned_premium DECIMAL(12, 2)

);



CREATE TABLE claim (

    claim_id INT PRIMARY KEY,

    claim_number VARCHAR(20) UNIQUE,

    policy_id INT REFERENCES policy(policy_id),

    date_of_loss DATE,

    report_date DATE,

    claim_status VARCHAR(20),     -- 'Open', 'Closed', 'Reopened'

    current_reserve DECIMAL(12, 2),

    paid_indemnity DECIMAL(12, 2),

    paid_lae DECIMAL(12, 2),

    fraud_score INT               -- 0 to 100

);



-- Insert Realistic Sample Data

INSERT INTO policyholder VALUES

(101, 'David', 'Smith', 'SW1A 1AA', 740),

(102, 'Emma', 'Taylor', 'EC1A 1BB', 620),

(103, 'Klaus', 'Mueller', '80331', 810);



INSERT INTO policy VALUES

(1, 'POL-UK-001', 101, 'Commercial Property', '2025-01-01', '2025-12-31', 'Active', 50000.00, 50000.00),

(2, 'POL-UK-002', 102, 'Personal Auto', '2025-03-01', '2026-02-28', 'Active', 1200.00, 1000.00),

(3, 'POL-DE-003', 103, 'Commercial Property', '2025-01-01', '2025-12-31', 'Active', 80000.00, 80000.00);



INSERT INTO claim VALUES

(501, 'CLM-2025-01', 1, '2025-04-10', '2025-04-12', 'Open', 15000.00, 12000.00, 2500.00, 15),

(502, 'CLM-2025-02', 2, '2025-05-20', '2025-05-20', 'Closed', 0.00, 850.00, 150.00, 85),

(503, 'CLM-2025-03', 3, '2025-07-15', '2025-07-16', 'Open', 45000.00, 10000.00, 5000.00, 20);

```



---



## 3. Mission-Critical Insurance SQL Queries



### Query 1: Loss Ratio Calculation by Line of Business

Computes Incurred Losses (Paid Losses + Open Reserves + LAE) and divides by Net Earned Premium.



```sql

SELECT 

    p.line_of_business,

    COUNT(DISTINCT p.policy_id) AS total_policies,

    SUM(p.net_earned_premium) AS total_earned_premium,

    COALESCE(SUM(c.paid_indemnity + c.paid_lae + c.current_reserve), 0) AS total_incurred_losses,

    ROUND(

        (COALESCE(SUM(c.paid_indemnity + c.paid_lae + c.current_reserve), 0) / 

        NULLIF(SUM(p.net_earned_premium), 0)) * 100, 2

    ) AS loss_ratio_percentage

FROM 

    policy p

LEFT JOIN 

    claim c ON p.policy_id = c.policy_id

GROUP BY 

    p.line_of_business

ORDER BY 

    loss_ratio_percentage DESC;

```



### Query 2: Claims Aging Analysis in 30-Day Buckets

Evaluates operational claims turnaround time from Report Date to current date for open claims.



```sql

SELECT 

    c.claim_number,

    p.policy_number,

    p.line_of_business,

    c.report_date,

    c.current_reserve,

    CURRENT_DATE - c.report_date AS days_open,

    CASE 

        WHEN (CURRENT_DATE - c.report_date) <= 30 THEN '0 - 30 Days (Fast Track)'

        WHEN (CURRENT_DATE - c.report_date) BETWEEN 31 AND 60 THEN '31 - 60 Days (Standard)'

        WHEN (CURRENT_DATE - c.report_date) BETWEEN 61 AND 90 THEN '61 - 90 Days (Delayed)'

        ELSE '90+ Days (Severe Bottleneck / Escalated)'

    END AS aging_bucket

FROM 

    claim c

JOIN 

    policy p ON c.policy_id = p.policy_id

WHERE 

    c.claim_status = 'Open'

ORDER BY 

    days_open DESC;

```



### Query 3: Window Functions â€" Identifying Top 3 Most Expensive Claims per Line of Business



```sql

WITH RankedClaims AS (

    SELECT 

        p.line_of_business,

        c.claim_number,

        c.date_of_loss,

        (c.paid_indemnity + c.current_reserve) AS total_loss_cost,

        DENSE_RANK() OVER (

            PARTITION BY p.line_of_business 

            ORDER BY (c.paid_indemnity + c.current_reserve) DESC

        ) AS rank_in_lob

    FROM 

        claim c

    JOIN 

        policy p ON c.policy_id = p.policy_id

)

SELECT 

    line_of_business,

    rank_in_lob,

    claim_number,

    date_of_loss,

    total_loss_cost

FROM 

    RankedClaims

WHERE 

    rank_in_lob <= 3;

```

