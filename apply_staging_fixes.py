import os
import re

STAGING = r"C:\Users\divya\DKS_Godrej_Staging"

def apply_fixes():
    print("Applying fixes to staging directory...")

    # 1. Fix compensation_and_benefits.md typo: Rs. 12,00,0 -> Rs. 12,000
    p_comp = os.path.join(STAGING, "00_COMPANY_AND_ROLE_RESEARCH", "compensation_and_benefits.md")
    with open(p_comp, "r", encoding="utf-8") as f:
        txt = f.read()
    txt = txt.replace("Rs. 12,00,0", "Rs. 12,000")
    with open(p_comp, "w", encoding="utf-8") as f:
        f.write(txt)
    print("  [OK] compensation_and_benefits.md updated.")

    # 2. Add Section 5 Provenance Triangulation to original_jd_extraction.md
    p_jd = os.path.join(STAGING, "00_COMPANY_AND_ROLE_RESEARCH", "original_jd_extraction.md")
    with open(p_jd, "r", encoding="utf-8") as f:
        txt = f.read()
    if "## 5. Provenance Triangulation" not in txt:
        section_5 = """

---

## 5. Provenance Triangulation: Proforma vs. Summersault JD vs. Historical CSV

To ensure absolute source integrity and prevent unverified assumptions from contaminating candidate preparation, the following matrix reconciles the primary source documents:

| Parameter | Verified Placement Proforma | Summersault 2027 Operations JD (PDF) | Historical CSV Record (Row 166) | Synthesis & Final Reconciled Status |
|---|---|---|---|---|
| **Designation** | Assistant Manager - Civil Execution | Assistant Manager - Civil Execution (Page 6) | Assistant Manager (Civil Execution) | `[PROFORMA]` Confirmed |
| **Annual CTC** | Rs. 18,00,000 (INR 18 LPA) | Rs. 18 Lacs (Page 6) | Rs. 18,00,000 | `[PROFORMA]` Confirmed fixed CTC |
| **Joining Bonus** | *Not listed* | *Not listed* | Rs. 3,00,000 (after 6 months) | `[HISTORICAL CSV RECORD - UNCONFIRMED FOR 2026]` |
| **Retention Bonus** | *Not listed* | *Not listed* | Rs. 3,00,000 (after 24 months) | `[HISTORICAL CSV RECORD - UNCONFIRMED FOR 2026]` |
| **Academic Eligibility** | *Pending SPO Confirmation Matrix* | Full Time Campus (Cluster A) | Master's in Civil Engineering from Tier-1 College | `[UNVERIFIED - PENDING SPO CONFIRMATION]` for M.Tech HWRE branch eligibility |
| **Job Nature & Locations** | 100% On-Site Projects; MMR, NCR, BLR, HYD, Pune | 100% On-Site; MMR, NCR, Bangalore, Hyderabad, Pune (Page 6) | On-site Construction Projects | `[PRIMARY-CONFIRMED]` Confirmed |
| **Internship Track** | *Not applicable for full-time role* | 2 Months; Rs. 25,000/month stipend (Pages 4-5) | *Not listed* | `[PRIMARY-CONFIRMED]` Distinct 2-month summer internship track |
"""
        txt = txt.strip() + "\n" + section_5
        with open(p_jd, "w", encoding="utf-8") as f:
            f.write(txt)
    print("  [OK] original_jd_extraction.md updated with Section 5 Provenance Triangulation.")

    # 3. Update README.md Section 4 with repository-relative Markdown links
    p_readme = os.path.join(STAGING, "README.md")
    with open(p_readme, "r", encoding="utf-8") as f:
        txt = f.read()
    
    old_sec4 = """## 4. Module Architecture & Folder Structure

- `00_COMPANY_AND_ROLE_RESEARCH/`: Authoritative facts, JD extraction table, 14 cities/123 projects data, and culture.
- `01_PREPARATION_ROADMAP/`: Strategy, priority matrix, 7-day emergency plan, 14-day plan, and revision checklist.
- `02_CONSTRUCTION_EXECUTION/`: Lifecycle, RCC execution, concrete tech, Mivan formwork, waterproofing, checklists.
- `03_STRUCTURAL_AND_CIVIL_ENGINEERING/`: Load paths, LSM, materials, deep basements/shoring, and 30 numericals.
- `04_QUALITY_AND_SAFETY/`: QA/QC, ITPs, defect forensics, safety (BOCW/NBC), and code registry.
- `05_PROJECT_MANAGEMENT/`: WBS, CPM, productivity, IS 1200 QS, BOQ rate analysis, RA bills, PMC coordination, delays, controls.
- `06_ASSESSMENT_PREPARATION/`: 250 technical MCQs, 40 aptitude Qs, 30 numericals, 25 scenarios, 2 mock tests with answer keys.
- `07_PRACTICAL_EXERCISES/`: Multi-stage checklist, CPM schedule script, BOQ script, QA/QC dashboard, 30-activity KPI tracker, Executive MPR, Execution Calculators.
- `08_INTERVIEW_PREPARATION/`: 60 technical Qs, 25 scenarios, 15 company Qs, 25 behavioural Qs, 25 HR Qs, 40 role-specific Qs.
- `09_CANDIDATE_FIT_AND_CV/`: Skill gaps, project mapping, resume recommendations, and 2-minute elevator pitch.
- `10_TRACKING_AND_REVISION/`: Preparation tracker, scorecards, weak topics, and revision logs."""

    new_sec4 = """## 4. Module Architecture & Folder Structure

- [`00_COMPANY_AND_ROLE_RESEARCH/`](./00_COMPANY_AND_ROLE_RESEARCH/company_overview.md): Authoritative facts, JD extraction table, 14 cities/123 projects data, and culture.
- [`01_PREPARATION_ROADMAP/`](./01_PREPARATION_ROADMAP/preparation_strategy.md): Strategy, priority matrix, 7-day emergency plan, 14-day plan, and revision checklist.
- [`02_CONSTRUCTION_EXECUTION/`](./02_CONSTRUCTION_EXECUTION/building_construction.md): Lifecycle, RCC execution, concrete tech, Mivan formwork, waterproofing, checklists.
- [`03_STRUCTURAL_AND_CIVIL_ENGINEERING/`](./03_STRUCTURAL_AND_CIVIL_ENGINEERING/structural_fundamentals.md): Load paths, LSM, materials, deep basements/shoring, and 30 numericals.
- [`04_QUALITY_AND_SAFETY/`](./04_QUALITY_AND_SAFETY/qaqc.md): QA/QC, ITPs, defect forensics, safety (BOCW/NBC), and code registry.
- [`05_PROJECT_MANAGEMENT/`](./05_PROJECT_MANAGEMENT/construction_planning.md): WBS, CPM, productivity, IS 1200 QS, BOQ rate analysis, RA bills, PMC coordination, delays, controls.
- [`06_ASSESSMENT_PREPARATION/`](./06_ASSESSMENT_PREPARATION/mock_tests/mock_test_1.md): 250 technical MCQs, 40 aptitude Qs, 30 numericals, 25 scenarios, 2 mock tests with answer keys.
- [`07_PRACTICAL_EXERCISES/`](./07_PRACTICAL_EXERCISES/execution_calculators/test_execution_calculators.py): Multi-stage checklist, CPM schedule script, BOQ script, QA/QC dashboard, 30-activity KPI tracker, Executive MPR, Execution Calculators.
- [`08_INTERVIEW_PREPARATION/`](./08_INTERVIEW_PREPARATION/technical_interview.md): 60 technical Qs, 25 scenarios, 15 company Qs, 25 behavioural Qs, 25 HR Qs, 40 role-specific Qs.
- [`09_CANDIDATE_FIT_AND_CV/`](./09_CANDIDATE_FIT_AND_CV/project_mapping.md): Skill gaps, project mapping, resume recommendations, and 2-minute elevator pitch.
- [`10_TRACKING_AND_REVISION/`](./10_TRACKING_AND_REVISION/preparation_tracker.md): Preparation tracker, scorecards, weak topics, and revision logs."""

    if old_sec4 in txt:
        txt = txt.replace(old_sec4, new_sec4)
        with open(p_readme, "w", encoding="utf-8") as f:
            f.write(txt)
        print("  [OK] README.md updated with relative navigation links.")
    else:
        print("  [WARN] README.md old Section 4 not matched exactly, checking...")

    # 4. Update 03_STRUCTURAL_AND_CIVIL_ENGINEERING/engineering_numericals.md Q30
    p_num03 = os.path.join(STAGING, "03_STRUCTURAL_AND_CIVIL_ENGINEERING", "engineering_numericals.md")
    with open(p_num03, "r", encoding="utf-8") as f:
        txt = f.read()
    
    old_q30 = """### Q30. Contractor Running Account (RA) Bill Net Payable
- **Problem:** Contractor submits RA Bill #5 for gross executed work of Rs. 40,00,000. Contract terms: Retention money = 5%, Mobilization advance recovery = 10%, TDS under Income Tax = 2%, TDS under GST = 2%, Work Contract Labor Cess = 1%. Calculate net payable amount.
- **Calculation:**
  - Gross Bill Amount = Rs. 40,00,000
  - Retention Money (5%) = Rs. 2,00,000
  - Mobilization Advance Recovery (10%) = Rs. 4,00,000
  - Subtotal after contract recoveries = Rs. 34,00,000
  - TDS (2% on gross) = Rs. 80,000
  - GST TDS (2% on gross) = Rs. 80,000
  - Labor Cess (1% on gross) = Rs. 40,00,000 \\times 1% = Rs. 40,000
  - Total statutory tax deductions = Rs. 2,00,000
  - **Net Certified Amount Payable:** Rs. 34,00,000 - Rs. 2,00,000 = **Rs. 32,00,000**"""

    new_q30 = """### Q30. Contractor Running Account (RA) Bill Net Payable
- **Problem:** A corporate civil contractor submits Running Account (RA) Bill #5 for gross executed work of Rs. 40,00,000. Contract terms: Retention money = 5% (released after Defect Liability Period), Mobilization advance recovery = 10% pro-rata. Statutory withholdings: TDS under Section 194C of Income Tax Act = 2% (corporate entity), GST TDS under Section 51 of CGST Act = 2% (contract value > Rs. 2.5 Lakhs), Labour Welfare Cess under BOCW Act 1996 = 1%. Note that deductions are contract-dependent and statutory, not universal constants. Calculate the net payable certified amount released to the contractor.
- **Calculation:**
  - Gross Bill Amount = Rs. 40,00,000
  - Contractual Recoveries:
    - Retention Money (5% per contract agreement): $40,00,000 \\times 0.05 = \\text{Rs. } 2,00,000$
    - Mobilization Advance Recovery (10% pro-rata per contract): $40,00,000 \\times 0.10 = \\text{Rs. } 4,00,000$
    - Subtotal after contract recoveries = $40,00,000 - 2,00,000 - 4,00,000 = \\text{Rs. } 34,00,000$
  - Statutory Tax Deductions:
    - TDS under Section 194C (2% on gross): $40,00,000 \\times 0.02 = \\text{Rs. } 80,000$
    - GST TDS under Section 51 of CGST Act (2% on taxable value): $40,00,000 \\times 0.02 = \\text{Rs. } 80,000$
    - Labour Welfare Cess under BOCW Act 1996 (1% on gross): $40,00,000 \\times 0.01 = \\text{Rs. } 40,000$
    - Total statutory withholdings: $80,000 + 80,000 + 40,000 = \\text{Rs. } 2,00,000$
  - **Net Certified Amount Payable:** Rs. 34,00,000 - Rs. 2,00,000 = **Rs. 32,00,000**"""

    if old_q30 in txt:
        txt = txt.replace(old_q30, new_q30)
        with open(p_num03, "w", encoding="utf-8") as f:
            f.write(txt)
        print("  [OK] 03 engineering_numericals.md Q30 updated.")
    else:
        print("  [WARN] 03 engineering_numericals.md old Q30 not matched exactly.")

    # 5. Fix Problem 30 typo and Problem 17 span in structural_and_execution_numericals.md
    p_num06 = os.path.join(STAGING, "06_ASSESSMENT_PREPARATION", "engineering_numericals", "structural_and_execution_numericals.md")
    with open(p_num06, "r", encoding="utf-8") as f:
        txt = f.read()
    
    txt = txt.replace("$$40,00,000 \\times 0.01 = \\text{Rs. } 40,00,000 \\times 1\\% = \\text{Rs. } 40,00,000$$",
                      "$$40,00,000 \\times 0.01 = \\text{Rs. } 40,000$$")
    
    txt = txt.replace("An M30 grade concrete floor slab specification requires concrete to achieve at least $70\\% f_{ck}$ before soffit formwork props can be safely stripped.",
                      "An M30 grade concrete floor slab spanning up to $4.5\\text{ m}$ specification requires concrete to achieve at least $70\\% f_{ck}$ before soffit formwork props can be safely stripped (IS 456:2000 Clause 11.3 Table 1 requires minimum 7 days).")
    
    with open(p_num06, "w", encoding="utf-8") as f:
        f.write(txt)
    print("  [OK] structural_and_execution_numericals.md Problem 30 typo & Problem 17 span condition fixed.")

    # 6. Fix IS 456 Table 11 -> Clause 15.2.2 for sampling frequency in qaqc_mcqs.md
    p_qa = os.path.join(STAGING, "06_ASSESSMENT_PREPARATION", "technical_test", "qaqc_mcqs.md")
    with open(p_qa, "r", encoding="utf-8") as f:
        txt = f.read()
    txt = txt.replace("### Q5. Under IS 456 Table 11, what is the mandatory sampling frequency",
                      "### Q5. Under IS 456:2000 Clause 15.2.2, what is the mandatory sampling frequency")
    txt = txt.replace("**Standard Reference:** IS 456:2000 Table 11\n**Units & Assumptions:** Cube samples; each sample consists of 3 specimens\n**Technical Explanation:** Under IS 456 Table 11",
                      "**Standard Reference:** IS 456:2000 Clause 15.2.2 (Frequency of Sampling)\n**Units & Assumptions:** Cube samples; each sample consists of 3 specimens\n**Technical Explanation:** Under IS 456 Clause 15.2.2 (Table 11 governs acceptance criteria, while Clause 15.2.2 defines sampling frequency)")
    txt = txt.replace("### Q6. Under IS 456 Table 11, what is the concrete cube sampling requirement for a large continuous raft pour of 320 cu.m?",
                      "### Q6. Under IS 456:2000 Clause 15.2.2, what is the concrete cube sampling requirement for a large continuous raft pour of 320 cu.m?")
    txt = txt.replace("**Standard Reference:** IS 456:2000 Table 11\n**Units & Assumptions:** Large pour sampling rules.\n**Technical Explanation:** Table 11 specifies:",
                      "**Standard Reference:** IS 456:2000 Clause 15.2.2 (Frequency of Sampling)\n**Units & Assumptions:** Large pour sampling rules.\n**Technical Explanation:** Clause 15.2.2 specifies:")
    with open(p_qa, "w", encoding="utf-8") as f:
        f.write(txt)
    print("  [OK] qaqc_mcqs.md Q5 & Q6 updated with Clause 15.2.2.")

    # 7. Fix mock_test_2.md Q25 & Q26
    p_m2 = os.path.join(STAGING, "06_ASSESSMENT_PREPARATION", "mock_tests", "mock_test_2.md")
    with open(p_m2, "r", encoding="utf-8") as f:
        txt = f.read()
    txt = txt.replace("### Q25. [QA/QC Governance] Under IS 456 Table 11, what is the mandatory sampling frequency",
                      "### Q25. [QA/QC Governance] Under IS 456:2000 Clause 15.2.2, what is the mandatory sampling frequency")
    txt = txt.replace("### Q26. [QA/QC Governance] Under IS 456 Table 11, what is the concrete cube sampling requirement",
                      "### Q26. [QA/QC Governance] Under IS 456:2000 Clause 15.2.2, what is the concrete cube sampling requirement")
    with open(p_m2, "w", encoding="utf-8") as f:
        f.write(txt)
    print("  [OK] mock_test_2.md Q25 & Q26 updated.")

    # 8. Fix mock_test_2_solutions.md Q25 & Q26
    p_m2_sol = os.path.join(STAGING, "06_ASSESSMENT_PREPARATION", "answer_keys", "mock_test_2_solutions.md")
    with open(p_m2_sol, "r", encoding="utf-8") as f:
        txt = f.read()
    txt = txt.replace("### Q25. [QA/QC Governance] Under IS 456 Table 11, what is the mandatory sampling frequency",
                      "### Q25. [QA/QC Governance] Under IS 456:2000 Clause 15.2.2, what is the mandatory sampling frequency")
    txt = txt.replace("**Standard / Principle:** IS 456:2000 Table 11\n**Detailed Solution:** IS 456 Table 11 mandates:",
                      "**Standard / Principle:** IS 456:2000 Clause 15.2.2 (Frequency of Sampling)\n**Detailed Solution:** IS 456 Clause 15.2.2 mandates (Note: Table 11 governs acceptance criteria, while Clause 15.2.2 specifies frequency):")
    txt = txt.replace("### Q26. [QA/QC Governance] Under IS 456 Table 11, what is the concrete cube sampling requirement",
                      "### Q26. [QA/QC Governance] Under IS 456:2000 Clause 15.2.2, what is the concrete cube sampling requirement")
    txt = txt.replace("**Standard / Principle:** IS 456:2000 Table 11\n**Detailed Solution:** For pours > 50 m3:",
                      "**Standard / Principle:** IS 456:2000 Clause 15.2.2 (Frequency of Sampling)\n**Detailed Solution:** For pours > 50 m3 per Clause 15.2.2:")
    with open(p_m2_sol, "w", encoding="utf-8") as f:
        f.write(txt)
    print("  [OK] mock_test_2_solutions.md Q25 & Q26 updated.")

    # 9. Fix concrete_mix_design.py coarse aggregate moisture adjustment
    p_mix = os.path.join(STAGING, "07_PRACTICAL_EXERCISES", "execution_calculators", "concrete_mix_design.py")
    with open(p_mix, "r", encoding="utf-8") as f:
        txt = f.read()
    
    old_adj = """    @classmethod
    def adjust_batch_water_for_moisture(cls, design_water: float, fine_agg_qty: float, fine_moisture_pct: float,
                                         coarse_agg_qty: float, coarse_absorption_pct: float):
        \"\"\"
        Adjusts plant batch water for free surface moisture in sand and water absorption in coarse aggregate.
        \"\"\"
        fine_water = fine_agg_qty * (fine_moisture_pct / 100.0)
        coarse_water = coarse_agg_qty * (coarse_absorption_pct / 100.0)
        net_contrib = fine_water - coarse_water
        net_water = design_water - net_contrib
        
        adjusted_fine = fine_agg_qty * (1.0 + fine_moisture_pct / 100.0)
        adjusted_coarse = coarse_agg_qty * (1.0 - coarse_absorption_pct / 100.0)
        
        return {
            "net_batch_water": round(net_water, 2),
            "adjusted_fine_agg": round(adjusted_fine, 2),
            "adjusted_coarse_agg": round(adjusted_coarse, 2),
            "water_from_sand": round(fine_water, 2),
            "water_absorbed_by_stone": round(coarse_water, 2)
        }"""

    new_adj = """    @classmethod
    def adjust_batch_water_for_moisture(cls, design_water: float, fine_agg_qty: float, fine_moisture_pct: float,
                                         coarse_agg_qty: float, coarse_absorption_pct: float,
                                         coarse_moisture_pct: float = 0.0):
        \"\"\"
        Adjusts plant batch water for free surface moisture in sand and water absorption in coarse aggregate per IS 10262:2019 Clause 5.6:
        - Free water contribution from sand = fine_agg_qty * (fine_moisture_pct / 100.0)
        - Water absorbed by dry stone = coarse_agg_qty * (coarse_absorption_pct / 100.0)
        - Free water from wet stone = coarse_agg_qty * (coarse_moisture_pct / 100.0)
        - Net batch water = design_water - (free water contributed) + (water absorbed)
        - Batched fine aggregate mass = fine_agg_qty * (1.0 + fine_moisture_pct / 100.0)
        - Batched coarse aggregate mass = coarse_agg_qty * (1.0 + coarse_moisture_pct / 100.0)
        \"\"\"
        fine_water = fine_agg_qty * (fine_moisture_pct / 100.0)
        coarse_water_absorbed = coarse_agg_qty * (coarse_absorption_pct / 100.0)
        coarse_water_surface = coarse_agg_qty * (coarse_moisture_pct / 100.0)
        
        net_contrib = (fine_water + coarse_water_surface) - coarse_water_absorbed
        net_water = design_water - net_contrib
        
        adjusted_fine = fine_agg_qty * (1.0 + fine_moisture_pct / 100.0)
        adjusted_coarse = coarse_agg_qty * (1.0 + coarse_moisture_pct / 100.0)
        
        return {
            "net_batch_water": round(net_water, 2),
            "adjusted_fine_agg": round(adjusted_fine, 2),
            "adjusted_coarse_agg": round(adjusted_coarse, 2),
            "water_from_sand": round(fine_water, 2),
            "water_absorbed_by_stone": round(coarse_water_absorbed, 2),
            "water_from_stone_surface": round(coarse_water_surface, 2)
        }"""

    if old_adj in txt:
        txt = txt.replace(old_adj, new_adj)
        with open(p_mix, "w", encoding="utf-8") as f:
            f.write(txt)
        print("  [OK] concrete_mix_design.py adjust_batch_water_for_moisture fixed.")
    else:
        print("  [WARN] concrete_mix_design.py old adjust_batch_water_for_moisture not matched.")

    # 10. Update test_execution_calculators.py
    p_tcalc = os.path.join(STAGING, "07_PRACTICAL_EXERCISES", "execution_calculators", "test_execution_calculators.py")
    with open(p_tcalc, "r", encoding="utf-8") as f:
        txt = f.read()
    
    old_test_m = """    def test_moisture_adjustment_variable_weather(self):
        # Design water: 152 L, sand moisture: 3%, stone absorption: 1%
        res = ConcreteMixDesignIS10262.adjust_batch_water_for_moisture(
            design_water=152.0,
            fine_agg_qty=700.0,
            fine_moisture_pct=3.0,
            coarse_agg_qty=1150.0,
            coarse_absorption_pct=1.0
        )
        self.assertEqual(res["net_batch_water"], 142.5)
        self.assertEqual(res["water_from_sand"], 21.0)
        self.assertEqual(res["water_absorbed_by_stone"], 11.5)"""

    new_test_m = """    def test_moisture_adjustment_variable_weather(self):
        # Design water: 152 L, sand moisture: 3%, stone dry with absorption: 1%
        res = ConcreteMixDesignIS10262.adjust_batch_water_for_moisture(
            design_water=152.0,
            fine_agg_qty=700.0,
            fine_moisture_pct=3.0,
            coarse_agg_qty=1150.0,
            coarse_absorption_pct=1.0
        )
        self.assertEqual(res["net_batch_water"], 142.5)
        self.assertEqual(res["water_from_sand"], 21.0)
        self.assertEqual(res["water_absorbed_by_stone"], 11.5)
        self.assertEqual(res["adjusted_fine_agg"], 721.0)
        self.assertEqual(res["adjusted_coarse_agg"], 1150.0) # Dry stone batch weight is unreduced

        # Scenario 2: Monsoon with coarse aggregate also having 1.5% surface moisture
        res2 = ConcreteMixDesignIS10262.adjust_batch_water_for_moisture(
            design_water=152.0,
            fine_agg_qty=700.0,
            fine_moisture_pct=4.0, # 28.0 L
            coarse_agg_qty=1150.0,
            coarse_absorption_pct=1.0, # 11.5 L absorbed
            coarse_moisture_pct=1.5 # 17.25 L surface water
        )
        # Net contrib = (28.0 + 17.25) - 11.5 = 33.75 L
        # Net water = 152.0 - 33.75 = 118.25 L
        self.assertEqual(res2["net_batch_water"], 118.25)
        self.assertEqual(res2["adjusted_fine_agg"], 728.0)
        self.assertEqual(res2["adjusted_coarse_agg"], 1167.25)"""

    if old_test_m in txt:
        txt = txt.replace(old_test_m, new_test_m)
        with open(p_tcalc, "w", encoding="utf-8") as f:
            f.write(txt)
        print("  [OK] test_execution_calculators.py updated with deep batching tests.")
    else:
        print("  [WARN] test_execution_calculators.py old test not matched.")

apply_fixes()
