# Technical Guide: Site MIS & Management Dashboards
## Data Architecture, Key Performance Indicators, S-Curves & Risk Registers

[![Module](https://img.shields.io/badge/Module-Site%20MIS%20Dashboards-blue.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/06_project-controls-and-mis/mis-and-dashboard.md)
[![Controls](https://img.shields.io/badge/Analytics-Excel%20%7C%20Python%20Controls-orange.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/09_case-studies/project-mis.md)
[![JD Link](https://img.shields.io/badge/JD%20Responsibility-12-green.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/01_company-and-role/jd-to-preparation-matrix.md)

---

## 1. MIS Dashboard Architecture for Factory Projects

The site Management Information System (MIS) synthesizes hundreds of daily site parameters into a clean, executive dashboard:

```
+----------------------------------------------------------------------------------------------------+
|                                    SHIMIZU EXECUTIVE SITE MIS DASHBOARD                            |
+----------------------------------------------------------------------------------------------------+
| [SCHEDULE HEALTH]          [COST & COMMERCIAL]           [QUALITY & TESTING]     [SAFETY AUDIT]    |
| Planned: 48.5%             Budget Value: Rs. 18.5 Cr     Cubes Cast (28d): 240   Safe Man-Hrs: 185k|
| Actual:  44.2%             Certified:    Rs. 7.8 Cr      Passed: 238 (99.2%)     LTI Free Days: 142|
| Variance: -4.3%            Pending Bills:Rs. 0.9 Cr      Open NCRs: 2            Open Hazards: 0   |
| SPI: 0.91 (Behind)         CPI: 1.02 (Under Budget)      ITP Hold Points: 100%   PPE Compliance:98%|
+----------------------------------------------------------------------------------------------------+
| [MATERIAL RECONCILIATION]  [MANPOWER STRENGTH]           [CRITICAL CONSTRAINTS & ACTIONS]          |
| Cement: +0.8% (Normal)     Direct Shimizu: 14            1. RFI #14 pending for trench crossing    |
| Steel:  -1.2% Scrap (OK)   Subcontractor: 112            2. Sango equipment drawing rev expected   |
| Diesel: 1,420 L utilized   Peak Committed: 140 (-20%)    3. Dewatering pump spare parts required   |
+----------------------------------------------------------------------------------------------------+
```

---

## 2. Executive Key Performance Indicators (KPIs)

1. **Schedule Variance (SV):** Quantifies delay in progress percentage points.
2. **Safe Man-Hours Worked without LTI:** Primary indicator of Shimizu safety compliance.
3. **Open NCR Aging:** Measures how quickly quality non-conformances are rectified (target $\le 7$ days).
4. **Steel Consumption & Scrap Margin:** Quantifies rebar optimization; target scrap $\le 2.5\%$.
5. **WIR First-Time Right Pass Rate:** Percentage of Work Inspection Requests approved by client on first submission (target $\ge 95\%$).
