# Audit Changelog & Remediation Record
## Godrej Properties -- Assistant Manager (Civil Execution) Preparation Package
### Placement Season 2026-27 | Rigorous Quality & Technical Audit

---

## 1. Executive Summary of Remediations

This audit and reconciliation was conducted to address all critical findings (P0, P1, P2) identified during repository review, ensuring absolute source integrity, candidate privacy, engineering accuracy, and portability.

| Finding Category | Severity | Issues Identified | Remediations Enacted |
|---|---|---|---|
| **P0 Compensation Discrepancy** | High | Unconfirmed historical ₹3L joining & ₹3L retention bonuses mixed with confirmed ₹18 LPA CTC; arithmetic error stating 2-year compensation as ₹24 Lakhs; typo in monthly site hardship allowance (`Rs. 12,00,0`). | Disentangled confirmed ₹18 LPA CTC tagged with `[PROFORMA]` from historical CSV data (Row 166) tagged with `[HISTORICAL CSV RECORD - UNCONFIRMED FOR 2026]`. Corrected 2-year base CTC to ₹36 Lakhs. Corrected monthly conveyance allowance to `Rs. 12,000`. |
| **P0 Eligibility Assumptions** | High | Historical M.Tech hiring treated as evidence of current M.Tech HWRE branch eligibility without SPO confirmation. | Formally classified M.Tech HWRE branch eligibility as `[UNVERIFIED - PENDING SPO CONFIRMATION]`. Maintained strategic narrative positioning core civil engineering foundation. |
| **P0 Source Provenance** | High | Overlapping attributions between Summersault 2027 JD, Placement Proforma, and historical CSV archive; `original_jd_extraction.md` lacked comparative reconciliation table. | Added Section 5 ("Provenance Triangulation: Proforma vs. Summersault JD vs. Historical CSV") to `original_jd_extraction.md`; aligned `placement_proforma.md`, `source_registry.md`, and `README.md`. |
| **P1 Assessment Recalculation & MCQ Consistency** | Medium | Truncated step-by-step solutions in numericals; copy-pasted "IS 456" tags on math aptitude solutions; LaTeX typo in Problem 30 (`Rs. 40,00,000` instead of `Rs. 40,000`); missing span boundary condition in Problem 17 (7-day stripping valid for spans up to 4.5m); option string mismatches in Q17 and Q20 of `construction_materials_and_concrete_mcqs.md` and Q18 of `construction_execution_mcqs.md`. | Recalculated all 30 standalone numericals with complete mathematical derivations; corrected math aptitude solution standards; fixed Problem 30 LaTeX typo and Problem 17 span condition; harmonized MCQ option strings and answer keys across all 290 MCQs. |
| **P1 BIS Code Citations (Table 11 vs Clause 15.2.2)** | Medium | Conflation of sampling frequency with acceptance criteria: Q5 & Q6 of `qaqc_mcqs.md` and Q25 & Q26 of `mock_test_2.md` / `mock_test_2_solutions.md` cited "IS 456 Table 11" for sampling frequency instead of Clause 15.2.2. | Corrected citations to `IS 456:2000 Clause 15.2.2 (Frequency of Sampling)`, maintaining Table 11 strictly for Characteristic Compressive Strength Acceptance Criteria. |
| **P1 Statutory Contractor Billing** | Medium | Deductions applied as generic constants without legal citations or contractual boundary conditions; Q30 in `03_STRUCTURAL_AND_CIVIL_ENGINEERING/engineering_numericals.md` lacked statutory sections. | Established exact statutory bases: Section 194C (TDS 1%/2%), Section 51 CGST (GST TDS 2%), BOCW Welfare Cess Act 1996 (1%), and contractual retention (5%-10%) / mobilization recovery (10%-15%). Explicitly annotated that deductions are contract-dependent and statutory, not universal constants. |
| **P1 Practical Exercises & Calculators** | Medium | `concrete_mix_design.py` erroneously reduced dry coarse aggregate batch weight by absorption percentage `(1.0 - coarse_absorption_pct / 100.0)`; tests did not assert batched aggregate masses. | Fixed coarse aggregate moisture adjustment logic in `concrete_mix_design.py` per IS 10262:2019 Clause 5.6: dry stone batch weight is unreduced, absorption adds to batch water, and surface moisture adds to stone weight; expanded unit tests in `test_execution_calculators.py` to verify dry and monsoon batching scenarios. |
| **P2 Repository Navigation** | Low | Hardcoded absolute Windows filesystem URLs in `README.md`; module directory list in README Section 4 lacked clickable relative links. | Replaced local absolute paths with repository-relative Markdown links (`./00_COMPANY_AND_ROLE_RESEARCH/company_overview.md`, etc.), fully linking all 10 module directories. |
| **Deep Validator Overhaul** | High | `validate_godrej_prep.py` previously only checked question counts and string matches, missing answer-option mismatches and calculator logic errors. | Overhauled validator with 11 test suites, including Suite 4 (pedagogical MCQ answer consistency across 290 MCQs), Suite 7 (content-level relative link resolution), Suite 10 (statutory billing & code compliance), and Suite 11 (dynamic unit testing of execution engines). |
| **Candidate Privacy Mandate** | Critical | Personal names, undergraduate college name, and specific project names present. | Scrubbed 100% of personal identifiers, replaced college name with "a premier National Institute of Technology (Tier-1 NIT)", and replaced project brand with generic "academic asset risk and bridge deterioration model". |

---

## 2. Detailed File Modifications

### A. Root & Research Documentation
- **`README.md`**:
  - Replaced absolute Windows filesystem links with relative links.
  - Added relative navigation links to all 10 module index files in Section 4.
  - Separated CTC: ₹18 LPA `[PROFORMA]` vs Bonuses `[HISTORICAL CSV RECORD - UNCONFIRMED FOR 2026]`.
  - Added caveat for M.Tech HWRE branch eligibility: `[UNVERIFIED - PENDING SPO CONFIRMATION]`.
  - Anonymized candidate background to "premier Tier-1 NIT" and generic asset risk modeling.
- **`00_COMPANY_AND_ROLE_RESEARCH/compensation_and_benefits.md`**:
  - Clarified fixed CTC vs historical unconfirmed joining/retention bonuses.
  - Corrected 2-year base calculation to ₹36 Lakhs.
  - Fixed monthly conveyance allowance typo (`Rs. 12,00,0` -> `Rs. 12,000`).
- **`00_COMPANY_AND_ROLE_RESEARCH/original_jd_extraction.md`**:
  - Added Section 5: "Provenance Triangulation: Proforma vs. Summersault JD vs. Historical CSV".
- **`00_COMPANY_AND_ROLE_RESEARCH/eligibility_verification.md`**:
  - Flagged M.Tech HWRE branch eligibility as `[UNVERIFIED - PENDING SPO CONFIRMATION]`.
  - Replaced undergraduate college name with "premier Tier-1 NIT".
- **`00_COMPANY_AND_ROLE_RESEARCH/placement_proforma.md`**:
  - Annotated ₹18 LPA CTC `[PROFORMA]` and unconfirmed historical bonuses.
  - Highlighted M.Tech HWRE branch opening uncertainty.
- **`00_COMPANY_AND_ROLE_RESEARCH/source_registry.md`**:
  - Added current standard editions: IS 4990:2011, IS 1199:2018, IS 516:2021, NBC 2016, Section 194C, Section 51 CGST Act, BOCW Act 1996.

### B. Engineering & Quality Standards
- **`03_STRUCTURAL_AND_CIVIL_ENGINEERING/engineering_numericals.md`**:
  - Q30: Expanded with Section 194C, Section 51 CGST Act, BOCW Welfare Cess Act 1996 citations, contract-dependency note, and step-by-step breakdown.
- **`04_QUALITY_AND_SAFETY/standards_and_codes.md`**:
  - Expanded master codes table with complete statutory and Indian Standard editions.
- **`05_PROJECT_MANAGEMENT/contractor_management.md`**:
  - Added comprehensive statutory withholdings matrix (Section 194C, Section 51, BOCW Cess).
  - Explicitly annotated that deductions are contract-dependent and statutory, not universal constants.

### C. Assessment & Numericals
- **`06_ASSESSMENT_PREPARATION/engineering_numericals/structural_and_execution_numericals.md`**:
  - Re-solved all 30 engineering problems with complete, unabridged step-by-step mathematical steps.
  - Fixed Problem 30 LaTeX typo (`Rs. 40,000` labor cess).
  - Clarified Problem 17 span condition ($\le 4.5\text{ m}$ for 7-day prop striking per IS 456 Clause 11.3 Table 1).
- **`06_ASSESSMENT_PREPARATION/technical_test/construction_materials_and_concrete_mcqs.md`**:
  - Harmonized Q17 options and answer (`6 cubes (3 for 7-day, 3 for 28-day)`).
  - Harmonized Q20 options and answer (`Alkali-Aggregate Reaction (AAR / ASR)`).
- **`06_ASSESSMENT_PREPARATION/technical_test/construction_execution_mcqs.md`**:
  - Harmonized Q18 options and answer (`Compressible polyurethane (PU) foam or rockwool`).
- **`06_ASSESSMENT_PREPARATION/technical_test/qaqc_mcqs.md`**:
  - Q5 & Q6: Corrected standard citation from Table 11 to `IS 456:2000 Clause 15.2.2 (Frequency of Sampling)`.
- **`06_ASSESSMENT_PREPARATION/mock_tests/mock_test_2.md` & `mock_test_2_solutions.md`**:
  - Q25 & Q26: Corrected question title and solutions to cite `IS 456:2000 Clause 15.2.2 (Frequency of Sampling)`.
- **`06_ASSESSMENT_PREPARATION/answer_keys/mock_test_1_solutions.md`**:
  - Corrected principle citations for Questions 36-50 where standard tags were improperly assigned.

### D. Practical Exercises & Execution Calculators
- Created and refined `07_PRACTICAL_EXERCISES/execution_calculators/`:
  - `concrete_mix_design.py`: IS 10262:2019 mix proportioning, corrected moisture adjustment logic where dry coarse aggregate batch weight is unreduced and surface moisture correctly adds to weight.
  - `bar_bending_schedule.py`: IS 2502 / SP 34 cutting lengths, bend deductions, unit weights, tonnage.
  - `earthwork_estimation.py`: IS 1200 Part 1 trapezoidal, prismoidal, and sloped trench volumes.
  - `contractor_ra_billing.py`: Statutory withholdings (TDS 194C, GST TDS 51, BOCW 1%) and contract recoveries.
  - `test_execution_calculators.py`: 14 dynamic unit tests testing variable inputs, dry vs wet batching, and statutory boundaries.

### E. Candidate Fit & Privacy
- **`08_INTERVIEW_PREPARATION/behavioural_interview.md`**:
  - Scrubbed project name and college name; replaced with generic academic asset risk modeling and Tier-1 NIT.
- **`08_INTERVIEW_PREPARATION/hr_questions.md`**:
  - Scrubbed undergraduate college references.
- **`09_CANDIDATE_FIT_AND_CV/introduction_and_pitch.md`**:
  - Scrubbed personal name and college name.
- **`09_CANDIDATE_FIT_AND_CV/project_mapping.md`**:
  - Replaced specific project brand with "Academic Asset Risk & Bridge Deterioration Model".
- **`09_CANDIDATE_FIT_AND_CV/resume_recommendations.md`**:
  - Scrubbed college and project names.
- **`09_CANDIDATE_FIT_AND_CV/skill_gap_analysis.md`**:
  - Scrubbed college and project names.

### F. Validation Suite & Deployment
- **`validate_godrej_prep.py`**:
  - Overhauled to include 11 comprehensive test suites: structural file integrity, question uniqueness, metadata completeness, MCQ answer consistency (290 MCQs verified against options), script execution, numerical consistency, relative link resolution (15 links verified), privacy & anonymity audit, provenance checks, statutory compliance, and dynamic calculator unit tests.
- **`deploy_godrej.ps1`**:
  - PowerShell deployment script leveraging Microsoft Word COM automation to deploy staged files directly to the target repository.
