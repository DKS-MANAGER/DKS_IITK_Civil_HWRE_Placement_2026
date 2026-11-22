# Practical Coding & Analysis Laboratories (`laboratories/`)

> **Repository Master Laboratories Suite**  
> **Target Profiles:** Analytics & Decision Science, Business Analyst, Data Analyst  
> **Execution Standard:** 100% Executable, fully tested Python scripts utilizing NumPy, Pandas, SciPy, and Scikit-Learn.

---

## 🔬 Overview of Laboratory Modules

| Lab # | Module File | Core Skills & Algorithms | Track Alignment | Primary Business / Engineering Deliverable |
| :---: | :--- | :--- | :--- | :--- |
| **Lab 01** | [`lab_01_sql_bi_analysis.py`](lab_01_sql_bi_analysis.py) | SQLite OLAP, Multi-table JOINs, CTEs, Windowing (`ROW_NUMBER`, `LEAD`, Trailing Averages), Pareto Ranking | **Data Analyst** | Executive Sales & Cohort Latency BI Report |
| **Lab 02** | [`lab_02_eda_quality_audit.py`](lab_02_eda_quality_audit.py) | 6-Dimension Data Hygiene, Outlier Detection (IQR / Z-score), Null Imputation, DQI Scoring | **Data Analyst** | Automated Enterprise Data Quality Scorecard |
| **Lab 03** | [`lab_03_customer_churn.py`](lab_03_customer_churn.py) | Logistic Regression, Random Forest, PR-AUC vs ROC-AUC, Cost-Optimized Threshold Selection | **Analytics** | LTV-Preserving Churn Prevention Engine |
| **Lab 04** | [`lab_04_ab_testing_analysis.py`](lab_04_ab_testing_analysis.py) | Sample Size & MDE Derivation, Chi-Square SRM Test, Z-test, CUPED Variance Reduction | **Analytics** | Trustworthy Online Controlled Experiment Suite |
| **Lab 05** | [`lab_05_time_series_forecasting.py`](lab_05_time_series_forecasting.py) | Stationarity Testing (ADF), Seasonal Decomposition, AR(1) Modeling, Rolling Origin Walk-Forward CV | **Analytics** | Hydrological Streamflow Forecasting Engine |
| **Lab 06** | [`lab_06_kpi_dashboard_metrics.py`](lab_06_kpi_dashboard_metrics.py) | SaaS Metrics (MRR, NRR, GRR, CAC, LTV), Marketplace CM1/CM2/CM3 Contribution Margins | **Business Analyst** | Commercial Unit Economics & Margin Health Model |
| **Lab 07** | [`lab_07_segmentation_clustering.py`](lab_07_segmentation_clustering.py) | RFM Behavioral Feature Engineering, Log Transform, K-Means Clustering, Silhouette Validation | **Analytics / BA** | Actionable Customer Persona Segmentation |
| **Lab 08** | [`lab_08_predictive_maintenance_infrastructure.py`](lab_08_predictive_maintenance_infrastructure.py) | BridgeRisk Replication: 2,500+ Assets, Severe Imbalance (<5%), Stratified CV, TreeSHAP Proxy, Triage Tiers | **Analytics / BA / DA** | Infrastructure Capital Allocation & Risk Triage |

---

## 🚀 How to Execute the Laboratories

Run any laboratory directly via Python:

```powershell
# Run individual laboratory
python 03_non_core/analytics/laboratories/lab_01_sql_bi_analysis.py
python 03_non_core/analytics/laboratories/lab_04_ab_testing_analysis.py
python 03_non_core/analytics/laboratories/lab_08_predictive_maintenance_infrastructure.py
```

All 8 laboratories are self-contained, generate their own verified synthetic datasets, run diagnostic assertions, and output complete analytical insights directly to the console.
