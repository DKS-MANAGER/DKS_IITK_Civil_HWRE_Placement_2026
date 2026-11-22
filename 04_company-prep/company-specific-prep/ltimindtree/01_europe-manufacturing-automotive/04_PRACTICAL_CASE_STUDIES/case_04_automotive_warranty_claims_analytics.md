# Case Study 04: Automotive Warranty Claims Analytics & Supplier Recovery

## Early Warning Quality Detection, Natural Language Processing & Cost Recovery



---



### 1. Executive Summary & Client Context

- **Client**: Pan-European Automotive Group (over 2.8 million vehicles under active warranty).

- **Business Challenge**: The OEM incurred **€420M annually** in dealer warranty claims. When components failed in the field, it took an average of **110 days** from initial customer complaint to engineering root cause identification. Consequently, thousands of vehicles continued rolling off assembly lines with defective parts before counter-measures were implemented. Furthermore, the OEM only recovered **31%** of eligible warranty costs from responsible Tier-1 suppliers due to lack of forensic part traceability.

- **Engagement Goal**: Build a big data warranty analytics platform ingesting dealership claims, telematics fault codes (DTC), and factory genealogy records to detect emerging quality spikes within **14 days** and automate supplier cost chargebacks.



---



### 2. Data Ingestion & Linkage Architecture



```

+-----------------------------------------------------------------------------------------------------------------+

|                               CASE 04: WARRANTY ANALYTICS DATA PLATFORM                                         |

+-----------------------------------------------------------------------------------------------------------------+

| DATA SOURCES                               DATA LAKEHOUSE (Delta Lake)             ANALYTICS & ML ENGINE        |

|                                                                                                                 |

| [Dealership Warranty Portal]                                                                                    |

|   - Labor Codes, Part Replacements, ===>                                                                        |

|     Technician Verbatim Comments                                                                                |

|                                         ===> [Silver Enriched Tables]         ===> [Weibull Reliability         |

| [Connected Vehicle Telematics]                 - VIN Entity Resolution               Analysis Engine]           |

|   - OBD-II Diagnostic Trouble Codes            - Part Number Standardization         - B10 Life Prediction      |

|     (DTC: U0100, P0300)                        - Dealership Bias Normalization       - Spike Anomaly Detection  |

|                                                                                              |                  |

| [Factory MES Genealogy Database]        ===>                                                 v                  |

|   - Shift, Station, Torque Tool,                                                   [NLP Claim Classifier]       |

|     Supplier Batch Code                                                            - Clinical Bert / RoBERTa    |

|                                                                                    - Topic Clustering           |

+-----------------------------------------------------------------------------------------------------------------+

```



---



### 3. Weibull Cumulative Failure Rate & Early Warning Algorithm



Automotive warranty reliability uses the **2-Parameter Weibull Distribution** to model component hazard rates:



$$F(t) = 1 - e^{-\left(\frac{t}{\eta}\right)^\beta}$$



- $t$: Time in service (or vehicle mileage).

- $\eta$ (Eta): Scale parameter (characteristic life where 63.2% of components fail).

- $\beta$ (Beta): Shape parameter indicating failure physics:

  - $\beta < 1.0$: **Infant Mortality** (manufacturing assembly error or defective supplier material batch).

  - $\beta \approx 1.0$: **Random Failures** (independent electrical transients).

  - $\beta > 1.0$: **Wear-out Failure** (fatigue, mechanical wear over time).



#### SQL Query for Dealer Warranty Spike Detection:

```sql

WITH claim_rates AS (

    SELECT 

        c.part_category,

        c.supplier_code,

        DATE_TRUNC('month', c.claim_date) AS claim_month,

        COUNT(c.claim_id) AS total_claims,

        COUNT(c.claim_id)::NUMERIC / NULLIF(v.active_fleet_size, 0) * 1000 AS claims_per_thousand (CPT)

    FROM fact_warranty_claims c

    JOIN dim_active_fleet v ON c.model_year = v.model_year AND c.engine_variant = v.engine_variant

    WHERE c.claim_date >= CURRENT_DATE - INTERVAL '12 months'

    GROUP BY c.part_category, c.supplier_code, DATE_TRUNC('month', c.claim_date), v.active_fleet_size

)

SELECT 

    part_category,

    supplier_code,

    claim_month,

    claims_per_thousand,

    AVG(claims_per_thousand) OVER (

        PARTITION BY part_category, supplier_code 

        ORDER BY claim_month 

        ROWS BETWEEN 3 PRECEDING AND 1 PRECEDING

    ) AS rolling_3m_avg_cpt,

    (claims_per_thousand - AVG(claims_per_thousand) OVER (

        PARTITION BY part_category, supplier_code 

        ORDER BY claim_month 

        ROWS BETWEEN 3 PRECEDING AND 1 PRECEDING

    )) / NULLIF(STDDEV(claims_per_thousand) OVER (

        PARTITION BY part_category, supplier_code 

        ORDER BY claim_month 

        ROWS BETWEEN 3 PRECEDING AND 1 PRECEDING

    ), 0) AS z_score_spike

FROM claim_rates

ORDER BY z_score_spike DESC NULLS LAST;

```



---



### 4. Consulting Business Impact

- **Detection Cycle Reduced from 110 Days to 16 Days**: An electric power steering harness pinch was detected within 16 days of initial batch delivery, preventing over 42,000 vehicles from being assembled with the defect.

- **Supplier Cost Recovery Rose to 68%**: Irrefutable factory genealogy linking specific supplier heat lot codes to dealership warranty failures enabled the OEM to recover an additional **€38.5M in supplier warranty chargebacks**.

