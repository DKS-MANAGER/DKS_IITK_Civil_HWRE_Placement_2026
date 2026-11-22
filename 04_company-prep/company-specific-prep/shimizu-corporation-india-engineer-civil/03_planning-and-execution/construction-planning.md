# Technical Guide: Construction Planning, CPM & PERT
## Work Breakdown Structure, Critical Path Method, Float & Resource Leveling

[![Module](https://img.shields.io/badge/Module-Construction%20Planning-blue.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/03_planning-and-execution/construction-planning.md)
[![Standards](https://img.shields.io/badge/Standards-CPM%20%7C%20PERT%20Theory-orange.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/11_resources/books.md)
[![JD Link](https://img.shields.io/badge/JD%20Responsibility-1%20%26%202-green.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/01_company-and-role/jd-to-preparation-matrix.md)

---

## 1. Work Breakdown Structure (WBS) for an Industrial Factory Project

A Work Breakdown Structure (WBS) decomposes the total project scope into deliverable-oriented work packages:

```
Level 1: Industrial Manufacturing Plant Project
  +-- Level 2: Substructure & Foundation Civil Works
        +-- Level 3: Heavy Equipment Foundations (Stamping Press Hall)
              +-- Level 4.1: Site Mobilization & Enabling Dewatering
              +-- Level 4.2: Bulk Soil Excavation & Carting
              +-- Level 4.3: Plain Cement Concrete (PCC) Blinding
              +-- Level 4.4: Shuttering Formwork & Embedment Towers
              +-- Level 4.5: Rebar Cutting, Bending & Cage Fixing
              +-- Level 4.6: Anchor Bolt Template Fixing & Total Station Survey
              +-- Level 4.7: Concrete Placement (RCC M35) & Continuous Curing
              +-- Level 4.8: Non-Shrink Pocket Grouting & Backfill Compaction
```

---

## 2. Critical Path Method (CPM) Calculations

In a CPM activity-on-node (AON) network, every activity $i$ has four time values calculated through forward and backward passes:

```
+----------------------------------------------------------------------------------------------------+
|                                    CPM NETWORK MATHEMATICAL EQUATIONS                              |
+----------------------------------------------------------------------------------------------------+
| 1. Forward Pass (Early Times):     ES_j = max(EF_i)                                                |
|                                    EF_j = ES_j + Duration_j                                        |
| 2. Backward Pass (Late Times):     LF_i = min(LS_j)                                                |
|                                    LS_i = LF_i - Duration_i                                        |
| 3. Total Float (TF):               TF_i = LS_i - ES_i = LF_i - EF_i                                |
| 4. Free Float (FF):                FF_i = min(ES_j) - EF_i                                         |
| 5. Independent Float (IF):         IF_i = max(0, min(ES_j) - max(LF_predecessors) - Duration_i)   |
| 6. Critical Path:                  Sequence of connected activities where TF = 0                   |
+----------------------------------------------------------------------------------------------------+
```

### Physical Meaning of Float
- **Total Float (TF):** Delay cushion that impacts neither the project completion date nor contractual milestones.
- **Free Float (FF):** Delay cushion that does not delay the early start of ANY immediate successor activity.
- **Zero Float Activity:** Critical activity; any delay directly delays project handover by an equal amount of days.

---

## 3. Project Crashing & Cost-Time Optimization

When a critical milestone is delayed, **project crashing** shortens the duration of critical path activities by adding resources (overtime, extra shifts, larger equipment):

$$\text{Cost Slope} = \frac{\text{Crash Cost} - \text{Normal Cost}}{\text{Normal Duration} - \text{Crash Duration}} = \frac{\Delta C}{\Delta T} \quad (? / \text{day})$$

### Crashing Protocol:
1. Identify the critical path.
2. Select the critical activity with the **lowest cost slope**.
3. Crash that activity until it reaches its minimum duration limit or a parallel critical path emerges.
4. Recalculate the network; repeat until the milestone target date is recovered.
