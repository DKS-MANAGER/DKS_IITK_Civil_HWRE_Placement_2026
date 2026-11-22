# Analytics, Business Analyst & Data Analyst Placement Preparation Hub

> **Target Roles:** Analytics Consultant, Decision Scientist, Machine Learning Analyst, Business Analyst, Management Consultant, Data Analyst, BI Analyst.  
> **Candidate Profile:** M.Tech Civil Engineering (Hydraulics & Water Resources Engineering), IIT Kanpur; B.Tech Civil Engineering, VNIT Nagpur.  
> **Core Computational Stack:** Python (NumPy, Pandas, SciPy, Scikit-Learn, Statsmodels), SQL (PostgreSQL, SQLite), Advanced Excel, Power BI / Tableau.  
> **Real Research Foundation:** Infrastructure Risk Modeling (BridgeRisk — XGBoost & SHAP; ROC-AUC 0.983, PR-AUC 0.854), Streamflow Time-Series Forecasting, ERA5 Climate Analytics & FAO-56 PET, Numerical CFD Modeling (OpenFOAM).

---

## 🧭 Career Track Architecture

The analytics placement preparation is organized into **three independent, specialized tracks** sharing a centralized 12-module framework:

```text
03_non_core/analytics/
├── README.md                          # Central placement gateway & navigation hub
├── analytics/                         # Track A: Analytics & Decision Science (ML, Stats, A/B Testing, Optimization)
├── business-analyst/                  # Track B: Business Analyst (Problem Structuring, MECE, KPIs, Requirements)
├── data-analyst/                      # Track C: Data Analyst (Relational Architecture, SQL, ETL Hygiene, Power BI)
├── laboratories/                      # 8 Executable Practical Python Laboratories (100% Tested & Verified)
├── REFERENCES/                        # Master Bibliography (Textbooks, Courses, Videos, Official Docs, Datasets)
└── audit/                             # Comprehensive Audit & Validation Suite (Inventory, Tracker, Validation Logs)
```

---

## 📊 Three-Track Comparison Matrix

| Track | Primary Target Roles | Core Skills & Focus | Master Playbook | Candidate Project Framing |
| :--- | :--- | :--- | :---: | :--- |
| **Track A: Analytics & Decision Science** | Decision Scientist, Analytics Consultant, ML Analyst, Growth Analyst | Statistical inference, A/B testing math, CUPED, loss functions, TreeSHAP, time-series forecasting. | [analytics/](analytics/README.md) | **Predictive Modeling & ML Defense:** Scale-pos-weight, PR-AUC vs ROC-AUC, TreeSHAP game theory. |
| **Track B: Business Analyst** | Business Analyst, Management Consultant, Commercial Operations Analyst | MECE structuring, issue trees, unit economics (SaaS, Marketplace), BRD/FRD, user stories, commercial cases. | [business-analyst/](business-analyst/README.md) | **Commercial Asset Management & ROI:** Preventative intervention ROI (4.2x capital savings), risk triage tiers. |
| **Track C: Data Analyst** | Data Analyst, Business Intelligence Analyst, Analytics Associate | Relational data architecture, Kimball star schema, complex SQL windowing, data quality, Power BI DAX. | [data-analyst/](data-analyst/README.md) | **Data Architecture & BI:** `fact_bridge_inspections` star schema, automated SQL hygiene, risk BI dashboards. |

---

## 🔬 Executable Practical Laboratories (`laboratories/`)

A dedicated suite of **8 fully executable, tested Python laboratory modules** in [`laboratories/`](laboratories/README.md):

1. **[`lab_01_sql_bi_analysis.py`](laboratories/lab_01_sql_bi_analysis.py):** SQLite OLAP, multi-table joins, CTEs, window functions (`ROW_NUMBER`, `LEAD`, moving averages), Pareto rank.
2. **[`lab_02_eda_quality_audit.py`](laboratories/lab_02_eda_quality_audit.py):** 6-dimension data quality audit, IQR outlier isolation, missingness imputation, Data Quality Index (DQI).
3. **[`lab_03_customer_churn.py`](laboratories/lab_03_customer_churn.py):** Imbalanced classification, Logistic Regression vs Random Forest, ROC-AUC, PR-AUC, cost-optimal threshold tuning.
4. **[`lab_04_ab_testing_analysis.py`](laboratories/lab_04_ab_testing_analysis.py):** Sample size & MDE calculation, Chi-Square SRM test, two-proportion z-test, CUPED variance reduction.
5. **[`lab_05_time_series_forecasting.py`](laboratories/lab_05_time_series_forecasting.py):** Stationarity tests (ADF), Box-Jenkins decomposition, AR(1) modeling, rolling walk-forward CV, residual white noise check.
6. **[`lab_06_kpi_dashboard_metrics.py`](laboratories/lab_06_kpi_dashboard_metrics.py):** SaaS unit economics (MRR, NRR, GRR, CAC, LTV) and Marketplace CM1/CM2/CM3 contribution margin decomposition.
7. **[`lab_07_segmentation_clustering.py`](laboratories/lab_07_segmentation_clustering.py):** RFM behavioral feature engineering, log transform, K-Means clustering, Silhouette score validation.
8. **[`lab_08_predictive_maintenance_infrastructure.py`](laboratories/lab_08_predictive_maintenance_infrastructure.py):** BridgeRisk replication across 2,500 assets, Stratified K-Fold CV, Gradient Boosting, ROC-AUC $\ge 0.90$, TreeSHAP proxy, capital triage tiers.

---

## 📚 Master Reference Library (`REFERENCES/`)

All learning material maps directly to verified academic and industry references:
- **[Books & Textbooks](REFERENCES/BOOKS_AND_TEXTBOOKS.md):** 15 verified textbooks (ISLR, Wasserman, Blitzstein, Casella-Berger, Kohavi, Silberschatz, BABOK, Minto, Tufte).
- **[Online Courses](REFERENCES/ONLINE_COURSES.md):** Curated curricula from MIT OCW, CS50, Stanford, NPTEL, Mode SQL, and Microsoft Learn.
- **[Video Lectures](REFERENCES/VIDEO_LECTURES.md):** High-yield playlists from StatQuest, 3Blue1Brown, and Alex The Analyst.
- **[Official Documentation](REFERENCES/OFFICIAL_DOCUMENTATION.md):** API specifications for Python, Pandas, SciPy, Scikit-Learn, PostgreSQL, and Power BI DAX.
- **[Datasets & Case Studies](REFERENCES/DATASETS_AND_CASE_STUDIES.md):** Public datasets including FHWA NBI, ECMWF ERA5, USGS Streamflow, FRED, data.gov.in, World Bank, UCI ML, and Olist.
- **[Reference Mapping](REFERENCES/REFERENCE_MAPPING.md):** Cross-topic bidirectional reference index.

---

## 📋 Comprehensive Audit Suite (`audit/`)

- **[File Inventory](audit/FILE_INVENTORY.md):** Complete line, byte, and purpose inventory across all files.
- **[File-by-File Audit](audit/FILE_BY_FILE_AUDIT.md):** Exhaustive individual evaluation of all 58 repository files.
- **[Upgrade Tracker](audit/UPGRADE_TRACKER.md):** Track-by-track status and phase progress log.
- **[Content Gap Report](audit/CONTENT_GAP_REPORT.md):** Detailed gap closure analysis.
- **[Duplication Report](audit/DUPLICATION_REPORT.md):** Persona boundary allocation and de-duplication rules.
- **[Broken Links Audit](audit/BROKEN_LINKS.md):** Link verification log (0 broken links).
- **[Validation Report](audit/VALIDATION_REPORT.md):** Test execution results and mathematical validation record.
