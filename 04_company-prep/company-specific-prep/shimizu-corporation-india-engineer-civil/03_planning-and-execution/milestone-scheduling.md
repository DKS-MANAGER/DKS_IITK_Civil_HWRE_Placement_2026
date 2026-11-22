# Technical Guide: Milestone Scheduling & Progress Monitoring
## Master Programme vs Look-Ahead Schedules, S-Curves & Delay Recovery

[![Module](https://img.shields.io/badge/Module-Milestone%20Scheduling-blue.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/03_planning-and-execution/milestone-scheduling.md)
[![Standards](https://img.shields.io/badge/Standards-EVM%20%7C%20Look--Ahead-orange.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/11_resources/books.md)
[![JD Link](https://img.shields.io/badge/JD%20Responsibility-1%2C%202%2C%2011-green.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/01_company-and-role/jd-to-preparation-matrix.md)

---

## 1. Schedule Hierarchy on Shimizu Industrial Projects

```
+----------------------------------------------------------------------------------------------------+
|                                    THE 4-LEVEL SCHEDULE HIERARCHY                                  |
+----------------------------------------------------------------------------------------------------+
| LEVEL 1: Executive Milestone Schedule (Key handover dates, contractual completion, client sign-off)|
| LEVEL 2: Master Project Programme (Major building packages: Foundations, PEB Erection, Flooring)   |
| LEVEL 3: Detailed Construction Schedule (Floor-wise, grid-wise sequence, resource-loaded in MSP/P6)|
| LEVEL 4: Look-Ahead Schedule (2-week / 3-week rolling field plan, daily work allocation & logistics)|
+----------------------------------------------------------------------------------------------------+
```

### The Difference between Milestone, Master & Look-Ahead Schedules
- **Milestone Schedule:** Zero-duration contractual events (e.g., *"Handover of Press Foundation to Mechanical Contractor on Day 90"*).
- **Master Programme:** The approved contractual baseline against which client delay claims and EOTs are measured.
- **Look-Ahead Schedule (Rolling 3-Week):** The operational engine of the site engineer. It filters activities scheduled for the next 21 days, audits whether drawings, materials, permits, and subcontractors are ready, and eliminates constraints before work starts.

---

## 2. Progress S-Curves & Earned Value Management (EVM)

The **Progress S-Curve** plots cumulative physical or financial % completion over project time. It follows an S-shape because daily progress is slow during initial site mobilization/earthwork, accelerates during structural concrete execution, and tapers during architectural punch listing.

```
+----------------------------------------------------------------------------------------------------+
|                                  EARNED VALUE MANAGEMENT (EVM) METRICS                             |
+----------------------------------------------------------------------------------------------------+
| Planned Value (PV):          Budgeted Cost of Work Scheduled (BCWS)                                |
| Earned Value (EV):           Budgeted Cost of Work Performed (BCWP)                                |
| Actual Cost (AC):            Actual Cost of Work Performed (ACWP)                                  |
| Schedule Variance (SV):      SV = EV - PV        (SV > 0: Ahead of schedule | SV < 0: Behind)      |
| Cost Variance (CV):          CV = EV - AC        (CV > 0: Under budget     | CV < 0: Over budget)  |
| Schedule Performance Index:  SPI = EV / PV       (SPI > 1.0: Favorable     | SPI < 1.0: Delay)     |
| Cost Performance Index:      CPI = EV / AC       (CPI > 1.0: Favorable     | CPI < 1.0: Over cost) |
+----------------------------------------------------------------------------------------------------+
```

---

## 3. Delay Identification & Recovery Planning

### The Delay Diagnostic Framework
When actual physical progress falls below planned baseline ($SPI < 1.0$):
1. **Identify the Delay Driver:** Was it an Owner-caused delay (delayed drawing release, late site access), Contractor-caused delay (subcontractor labor shortage, batching plant breakdown), or Neutral / Force Majeure (extreme monsoon rainfall)?
2. **Critical Path Impact:** Does the delayed activity have float, or does it consume critical path?
3. **Formulate Recovery Options:**
   - **Crashing:** Deploy a second rebar tying crew; extend shift from 8 to 12 hours.
   - **Fast-Tracking:** Begin underground drainage pipe laying concurrently with footing backfilling instead of strictly sequentially.
   - **Precast Substitution:** Replace in-situ cable trench walls with precast concrete U-troughs to eliminate formwork curing delays.
