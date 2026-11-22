# Technical Guide: Quality Assurance & Quality Control (QA/QC)
## Project Quality Plan, ITPs, Hold Points, NCR Workflow & Root Cause Analysis

[![Module](https://img.shields.io/badge/Module-QA%2FQC%20Systems-blue.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/04_quality-and-safety/qaqc.md)
[![Standards](https://img.shields.io/badge/Standards-ISO%209001%20%7C%20IS%20456-orange.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/11_resources/indian-standards.md)
[![JD Link](https://img.shields.io/badge/JD%20Responsibility-3%2C%205%2C%2013-green.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/01_company-and-role/jd-to-preparation-matrix.md)

---

## 1. Quality Assurance (QA) vs Quality Control (QC)

In Shimizu's operational framework:
- **Quality Assurance (QA):** Process-oriented prevention. Establishing systems, Project Quality Plans (PQP), standard operating procedures (SOPs), supplier audits, and calibration protocols to prevent defects before work starts.
- **Quality Control (QC):** Product-oriented detection. Field inspections, slump tests, cube compressive strength tests, core cutter field density checks, and Total Station dimensional verifications to identify deviations in executed work.

---

## 2. Inspection and Test Plan (ITP) Architecture

An **Inspection and Test Plan (ITP)** is the contractual document governing quality checkpoints for each construction activity:

```
+----------------------------------------------------------------------------------------------------+
|                               INSPECTION CHECKPOINT CLASSIFICATION                                 |
+----------------------------------------------------------------------------------------------------+
| HOLD POINT (H):     MANDATORY STOP. Work CANNOT proceed until formal joint inspection and written  |
|                     sign-off is executed by the designated authority (e.g., Pre-pour rebar check). |
| WITNESS POINT (W):  Notification given to inspector (minimum 24h). Inspector may attend; if absent,|
|                     contractor may proceed after logging internal inspection.                      |
| REVIEW POINT (R):   Document submission for review (e.g., Mill Test Certificate, Mix Design report)|
| SURVEILLANCE (S):   Random spot checks during ongoing operations (e.g., continuous curing audit).  |
+----------------------------------------------------------------------------------------------------+
```

### Representative ITP for a Reinforced Concrete Machine Foundation

| Activity / Stage | Quality Check Parameter | Governing Standard | Document Record | Subcontractor | Shimizu QC | Client / PMC |
|---|---|---|---|:---:|:---:|:---:|
| 1. Subgrade Prep | Compaction density $\ge 95\%$ MDD | IS 2720 Part 29 | FDT Report | 100% Check | Witness (W) | Hold (H) |
| 2. Blinding (PCC)| Thickness (100 mm), level $\pm 10$ mm| GFC Drawing | Level Survey | 100% Check | Witness (W) | Review (R) |
| 3. Rebar Fixing  | Bar dia, spacing, laps ($50\phi$), cover | IS 456 / BBS | Check Sheet | 100% Check | Hold (H) | Hold (H) |
| 4. Anchor Bolts  | Centerline coordinates, level $\pm 1$ mm | Equipment GA | Survey Sheet | 100% Check | Hold (H) | Hold (H) |
| 5. Formwork      | Plumbness, rigidity, foam seals | IS 14687 | Formwork Log | 100% Check | Hold (H) | Witness (W) |
| 6. Concrete Pour | Slump ($125 \pm 25$ mm), temperature, cubes | IS 1199 / IS 516 | Pour Card | 100% Check | Hold (H) | Witness (W) |
| 7. Curing (14 d) | Continuous wet burlap / curing compound | IS 456 Cl 13.5 | Curing Log | 100% Check | Surveillance | Surveillance |

---

## 3. Non-Conformance Reports (NCR) & CAPA Workflow

When executed work deviates from specifications, an **NCR** is formally raised:

```
+----------------------------------------------------------------------------------------------------+
|                                    STANDARD NCR LIFECYCLE                                          |
+----------------------------------------------------------------------------------------------------+
| 1. Detection & Logging:     Defect identified; photos taken; formal NCR issued within 24 hours     |
| 2. Quarantine:              Affected area tagged with warning tape; downstream activities halted   |
| 3. Root Cause Analysis:     Conduct 5-Why Analysis or Ishikawa Fishbone Diagram with subcontractor |
| 4. Correction (Immediate):  Short-term fix to repair the defective element                         |
| 5. Corrective Action:       Process modification to prevent recurrence on future elements          |
| 6. Preventive Action:       Site-wide tool box briefing / revision of SOP                          |
| 7. Re-Inspection & Closure: Verification of repaired work; formal sign-off by Shimizu & Client QC  |
+----------------------------------------------------------------------------------------------------+
```
