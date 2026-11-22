# Quality Assurance (QA) & Quality Control (QC) Systems
## Quality Governance, ITP Architecture, NCR Protocols & Root-Cause Forensics

> **Core Standards:** ISO 9001:2015, IS 456:2000, CPWD Quality Assurance Guidelines.

---

## 1. QA vs. QC: Operational Definitions in Real Estate Execution

```
+---------------------------------------+      +---------------------------------------+
|       QUALITY ASSURANCE (QA)          |      |        QUALITY CONTROL (QC)           |
|         (PROCESS-ORIENTED)            |      |          (PRODUCT-ORIENTED)           |
|                                       |      |                                       |
| * Method Statements & Work Procedures |      | * Field slump testing & cube breaks   |
| * Inspection and Test Plans (ITPs)    | ---> | * Rebar spacing & cover block audits  |
| * Quality audits of batching plants   |      | * Moisture & silt jar tests on sand   |
| * Calibration records of lab gauges   |      | * Visual inspection of de-shuttered RCC|
| * Defect prevention systems           |      | * Defect identification & NCR issuance|
+---------------------------------------+      +---------------------------------------+
```

- **Quality Assurance (Developer/Godrej AM Mandate):** Ensuring that robust systems, approved suppliers, calibrated batching plants, and certified method statements exist *before* work begins so that quality defects are structurally prevented.
- **Quality Control (PMC & Contractor Mandate):** Executing direct tests, taking physical measurements, inspecting rebar cages, and checking concrete slump during actual construction operations.

---

## 2. Request for Inspection (RFI / WIR) Workflow

```
[Contractor completes work stage (e.g. Slab Rebar)]
                       |
                       v
[Contractor QC Engineer conducts internal pre-check & signs checklist]
                       |
                       v
[Formal RFI submitted to PMC 24 hours prior to scheduled pour]
                       |
                       v
[Joint Site Inspection: Contractor QC + PMC Structural Inspector]
                       |
         +-------------+-------------+
         v                           v
[Minor Snags Identified]    [Major Non-Conformance]
         |                           |
         v                           v
[Contractor rectifies       [RFI REJECTED; Work Halted;
 snags within 4 hours]       NCR issued by PMC / Godrej AM]
         |
         v
[Joint Re-Inspection by Godrej Assistant Manager]
         |
         v
[Pour Card Signed by Contractor, PMC & Godrej AM -> Pour Commences]
```

---

## 3. Non-Conformance Report (NCR) & CAPA Workflow

When work fails to meet GFC drawings, specifications, or IS codes, an official **Non-Conformance Report (NCR)** is logged:
1. **Identification & Segregation:** Immediately tag and isolate the affected work area or material batch (e.g., failed steel consignment tagged with red spray paint).
2. **NCR Logging:** Document project name, location, date, specification violated, photographic evidence, and severity rating (Category A: Structural; Category B: Finishing/Workmanship; Category C: Minor Documentation).
3. **Corrective & Preventive Action (CAPA):**
   - *Immediate Correction:* Physical repair or replacement of defective member.
   - *Preventive Action:* Root-cause investigation eliminating recurring failure causes.
4. **Root-Cause Analysis (5-Whys Method):**
   - *Problem:* Concrete cube 28-day strength failed (21 MPa for M25).
   - *Why 1:* High w/c ratio on site.
   - *Why 2:* Transit mixer slump was low upon arrival, and labor added water.
   - *Why 3:* Traffic delayed transit mixer by 1.5 hours in hot sun.
   - *Why 4:* Dispatch batching was not staggered with traffic rush-hours.
   - *Why 5:* Central logistics failed to monitor GPS transit times.
   - *Root Solution:* Implement GPS dispatch tracking, mandate retarder admixture in summer, and enforce zero water addition policy with immediate mixer rejection.
