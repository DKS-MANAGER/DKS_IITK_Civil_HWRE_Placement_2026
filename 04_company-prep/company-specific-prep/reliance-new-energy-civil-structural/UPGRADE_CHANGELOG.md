# Upgrade Changelog: Reliance New Energy Civil / Structural Package

> **Release Version:** 2.1.0 (Rigorous Engineering Audit & Full-Scope Expansion)  
> **Target Date:** Placement Season 2026  
> **Scope:** Full-scope specialized transmission engineering upgrade for Manager / Team Member – Civil.

---

## 1. Summary of Changes & Engineering Fixes

This comprehensive audit and upgrade addresses critical technical omissions, mathematical precision issues, and assessments expansion:

### Major Upgrades & Root Cause Fixes Delivered
1. **Technical Question Bank Expansion (`09_assessments/technical-question-bank.md`):**
   - Transformed the truncated 10-question file into an exhaustive 40-question comprehensive bank systematically covering all 20 syllabus topics.
   - Every single question now contains: Unique ID (`RNEL-QB-001` to `RNEL-QB-040`), Topic & Subtopic, Difficulty, Question, Correct Answer, Detailed Explanation, Calculation Steps, Units & Assumptions, Standard Reference, Common Mistakes, and JD Mapping.
2. **Geotechnical & Foundation Numerical Problems (`05_geotechnical-and-foundations/numerical-problems.md`):**
   - Expanded from 1 problem to all 7 mandatory numerical problems: Pad chimney uplift under high GWT, pad bearing pressure with eccentricity, overturning stability ($FS > 7.9$), base sliding ($FS > 6.1$), simultaneous pad sizing formulation, RCC footing flexural reinforcement & one-way shear, and a 3-bored cast-in-situ pile group capacity check in coastal clay.
3. **Sag-Tension Numerical Suite (`02_sag-tension-and-clearance/numerical-problems.md`):**
   - Expanded from 3 problems to all 6 mandatory numerical problems: level ground sag, ruling span derivation, conductor blowout swing angle, exact cubic Change of State Equation root extraction ($T_2 = 22.925\text{ kN}$), steep hillside spans with negative weight span / insulator uplift, and differential sensitivity derivatives ($\partial S / \partial t = 7.83\text{ cm}/^\circ\text{C}$ and $\partial S / \partial L = 6.55\text{ cm}/\text{m}$).
4. **STAAD.Pro Script Coordinate & Loading Fix (`04_software/staad-pro.md`):**
   - Corrected global coordinate system convention: documented Y as vertical elevation, X as transverse, and Z as longitudinal.
   - Fixed joint loading commands from erroneous `FZ -35.0` (horizontal) to `FY -35.0` (vertical gravity), and broken-wire pull from `FY 50.0` to `FZ 50.0`.
5. **Cubic Change-of-State Exact Solution in Case Study 2 (`11_case-studies/sag-tension.md`):**
   - Formulated the exact cubic polynomial $T_2^3 + 111,353 T_2^2 - 1.16346 \times 10^{14} = 0$.
   - Replaced previously estimated values with exact root $T_2 = 28.81\text{ kN}$ and exact maximum hot sag $S_2 = 15.05\text{ m}$, verifying highway clearance ($22.95\text{ m} > 14.0\text{ m}$).
6. **Engineered Pile Group Redesign in Case Study 3 (`11_case-studies/foundation-design.md`):**
   - Completed the redesign section by engineering a 3-bored cast-in-situ pile group ($800\text{ mm}$ dia, $18\text{ m}$ depth) in coastal clay, proving $FS_{uplift} = 4.49 \gg 2.00$ and safe compression capacity.
7. **Bar Bending Schedule & Material Reconciliation in Case Study 4 (`11_case-studies/boq-and-bbs.md`):**
   - Provided the full BBS schedule table with bar marks, diameters, cutting lengths, bend deductions, unit weights, and material take-offs with field wastage reconciliation.
8. **Mock Tests Budgeting & Realignment (`09_assessments/mock-test-01.md`, `02.md`, `03.md`):**
   - Rectified total mark budgets and question counts across all 3 tests:
     - Mock Test 01: 50 Marks (10 MCQs x 2 = 20 Marks; 2 Numerical Problems x 15 = 30 Marks).
     - Mock Test 02: 50 Marks (10 MCQs x 2 = 20 Marks; 2 Numerical Problems x 15 = 30 Marks).
     - Mock Test 03: 75 Marks (15 MCQs x 2 = 30 Marks; 3 Integrated Problems x 15 = 45 Marks).
   - Provided complete, verified answer keys and solutions for all questions.
9. **Code & Loading Harmonization (`08_codes-and-regulations/` and `03_loading.../tower-loading.md`):**
   - Documented the dual risk factor frameworks: IS 802:1995 Table 1 ($K_1 = 1.00, 1.08, 1.15$) vs. CBIP Manual 323 / IEC 60826 ($1.00, 1.11, 1.23$).
   - Expanded IS 802, IS 5613, IS 456, IS 800, and CEA Regulations with specific clauses, clearances, and allowable stresses.

---

## 2. File Inventory

| Category | File Path | Status |
|---|---|---|
| Root Governance | `README.md`, `ROLE.md`, `PLACEMENT_FACTS.md`, `COMPANY_RESEARCH.md` | Verified |
| Root Governance | `ELIGIBILITY_AND_COMPENSATION.md`, `STUDY_GUIDE.md`, `READINESS_SCORECARD.md` | Verified |
| Root Governance | `STANDARDS_AND_CODES.md`, `SOURCES_AND_VERIFICATION.md`, `UPGRADE_CHANGELOG.md` | Upgraded to v2.1.0 |
| 01 Transmission Fund. | `01_transmission-fundamentals/transmission-line-basics.md` | Verified |
| 01 Transmission Fund. | `01_transmission-fundamentals/tower-types-and-configurations.md` | Verified |
| 01 Transmission Fund. | `01_transmission-fundamentals/conductor-and-insulator-systems.md` | Verified |
| 02 Sag-Tension | `02_sag-tension-and-clearance/sag-tension.md` | Verified |
| 02 Sag-Tension | `02_sag-tension-and-clearance/conductor-clearance.md` | Verified |
| 02 Sag-Tension | `02_sag-tension-and-clearance/numerical-problems.md` | Fully Overhauled (6 Problems) |
| 03 Loading & Struct. | `03_loading-and-structural-design/tower-loading.md` | Enhanced (K1 Harmonization) |
| 03 Loading & Struct. | `03_loading-and-structural-design/structural-analysis.md` | Verified |
| 03 Loading & Struct. | `03_loading-and-structural-design/steel-member-design.md` | Verified |
| 03 Loading & Struct. | `03_loading-and-structural-design/tower-optimization.md` | Verified |
| 04 Software | `04_software/pls-cadd.md`, `pls-tower.md`, `software-comparison.md` | Verified |
| 04 Software | `04_software/staad-pro.md` | Coordinate/Load Syntax Fixed |
| 05 Geotech & Found. | `05_geotechnical-and-foundations/geotechnical-report-interpretation.md` | Verified |
| 05 Geotech & Found. | `05_geotechnical-and-foundations/tower-foundation-types.md` | Verified |
| 05 Geotech & Found. | `05_geotechnical-and-foundations/foundation-design.md` | Verified |
| 05 Geotech & Found. | `05_geotechnical-and-foundations/numerical-problems.md` | Fully Overhauled (7 Problems) |
| 06 RCC & Detailing | `06_rcc-steel-and-detailing/rcc-design.md`, `steel-design.md`, `bbs-and-detailing.md` | Verified |
| 07 BOQ & Vendor | `07_boq-and-vendor-review/boq-and-quantity-takeoff.md`, `material-takeoff.md`, `vendor-submission-review.md` | Verified |
| 08 Codes & Regs | `08_codes-and-regulations/is-802.md`, `is-5613.md`, `is-456.md`, `is-800.md`, `cea-guidelines.md` | Fully Expanded & Cross-Referenced |
| 09 Assessments | `09_assessments/technical-question-bank.md` | Fully Overhauled (40 Questions across 20 Topics) |
| 09 Assessments | `09_assessments/numerical-problems.md` | Fully Overhauled (4 Comprehensive Problems) |
| 09 Assessments | `09_assessments/mock-test-01.md`, `mock-test-02.md`, `mock-test-03.md` | Rebudgeted & Complete (50, 50, 75 Marks) |
| 10 Interviews | `10_interviews/technical-interview.md`, `scenario-based-interview.md`, `hr-interview.md` | Verified |
| 11 Case Studies | `11_case-studies/tower-modelling.md`, `vendor-review.md` | Verified |
| 11 Case Studies | `11_case-studies/sag-tension.md` | Exact Cubic State Equation Root |
| 11 Case Studies | `11_case-studies/foundation-design.md` | Complete 3-Pile Bored Redesign |
| 11 Case Studies | `11_case-studies/boq-and-bbs.md` | Complete Detailed BBS & Reconciliation |
| 12 Candidate Fit | `12_candidate-fit/candidate-role-fit.md`, `transferable-skills.md`, `gap-analysis.md` | Verified |
| 13 Resources | `13_resources/books.md`, `courses-and-videos.md`, `official-documentation.md` | Verified |

---

## 3. Remaining Inquiries for HR & Placement Verification
1. Confirm with SPO whether `M.Tech Civil (HWRE)` is formally confirmed in portal eligibility matrix.
2. Clarify whether the ₹5.00 Lakh retention bonus is over and above the ₹15 LPA CTC or distributed.
