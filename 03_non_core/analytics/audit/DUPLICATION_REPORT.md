# Analytics Placement Track: De-Duplication & Persona Allocation Report

> **Standard:** Prevention of redundant content copying across tracks while preserving distinct professional personas.

---

## 1. Track Persona Boundaries

| Track | Directory | Target Profile & Professional Persona | Primary Analytical Focus |
| :--- | :--- | :--- | :--- |
| **Track A** | `analytics/` | Analytics Consultant, Decision Scientist, ML Analyst | Statistical inference, A/B testing math, loss functions, predictive modeling, TreeSHAP, time-series forecasting. |
| **Track B** | `business-analyst/` | Business Analyst, Management Consultant | Business problem structuring, MECE issue trees, requirements (BRD/FRD), process mapping, unit economics, commercial cases. |
| **Track C** | `data-analyst/` | Data Analyst, Business Intelligence Analyst | Relational database architecture, Kimball dimensional star schemas, SQL windowing, data hygiene, Power BI DAX. |

---

## 2. De-Duplication Architecture

1. **Shared Master Bibliography (`REFERENCES/`):**
   - Centralized all 15 textbooks, online courses, video playlists, official documentation, and public datasets in `REFERENCES/`. Subtracks link directly to these centralized records rather than duplicating bibliography lists.
2. **Shared Practical Laboratories (`laboratories/`):**
   - Executable coding laboratories are centralized in `03_non_core/analytics/laboratories/`. Each track links to relevant laboratories corresponding to its skill focus (e.g., Track A emphasizes Labs 3, 4, 5, 8; Track B emphasizes Labs 6, 7; Track C emphasizes Labs 1, 2).
3. **Distinct Project Translations in `11_projects.md`:**
   - BridgeRisk is analyzed through three distinct lenses:
     - Track A: XGBoost loss optimization, scale-pos-weight, PR-AUC vs ROC-AUC, TreeSHAP game theory.
     - Track B: Capital allocation triage, preventative maintenance ROI (4.2x savings), inspection capacity planning.
     - Track C: Relational star schema (`fact_bridge_inspections`), automated SQL reconciliation checks, executive Power BI dashboards.
