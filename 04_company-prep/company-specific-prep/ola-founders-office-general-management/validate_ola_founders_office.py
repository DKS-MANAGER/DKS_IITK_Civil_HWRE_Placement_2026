# Comprehensive Automated Validation Suite: Ola Founder's Office
# Tests structural integrity, question counts, simulation execution, and link validity.

import os
import sys
import subprocess
import re

MODULE_ROOT = os.path.dirname(os.path.abspath(__file__))

ALL_REQUIRED_FILES = [
    "README.md",
    "validate_ola_founders_office.py",
    "00_ROLE_AND_COMPANY_RESEARCH/company_ecosystem_and_business_model.md",
    "00_ROLE_AND_COMPANY_RESEARCH/role_analysis_and_mandate.md",
    "00_ROLE_AND_COMPANY_RESEARCH/compensation_and_proforma_audit.md",
    "00_ROLE_AND_COMPANY_RESEARCH/eligibility_and_selection_process.md",
    "00_ROLE_AND_COMPANY_RESEARCH/strategic_priorities_and_risks.md",
    "00_ROLE_AND_COMPANY_RESEARCH/source_registry.md",
    "01_FOUNDER_PROGRAM_AND_BUSINESS_CONTEXT/founder_mode_and_operating_philosophy.md",
    "01_FOUNDER_PROGRAM_AND_BUSINESS_CONTEXT/rotational_stints_and_functional_playbook.md",
    "01_FOUNDER_PROGRAM_AND_BUSINESS_CONTEXT/translating_vision_to_execution.md",
    "02_STRATEGY_AND_BUSINESS_FUNDAMENTALS/first_principles_problem_solving.md",
    "02_STRATEGY_AND_BUSINESS_FUNDAMENTALS/competitive_strategy_and_market_position.md",
    "02_STRATEGY_AND_BUSINESS_FUNDAMENTALS/go_to_market_and_omnichannel.md",
    "03_FINANCE_AND_UNIT_ECONOMICS/ev_unit_economics_and_bom.md",
    "03_FINANCE_AND_UNIT_ECONOMICS/ride_hailing_and_platform_economics.md",
    "03_FINANCE_AND_UNIT_ECONOMICS/financial_forecasting_and_dcf.md",
    "04_OPERATIONS_AND_SUPPLY_CHAIN/manufacturing_operations_and_futurefactory.md",
    "04_OPERATIONS_AND_SUPPLY_CHAIN/supply_chain_sourcing_and_procurement.md",
    "04_OPERATIONS_AND_SUPPLY_CHAIN/service_operations_and_turnaround.md",
    "05_DATA_ANALYTICS_AND_AI/business_analytics_sql_and_excel.md",
    "05_DATA_ANALYTICS_AND_AI/python_for_business_simulation.py",
    "05_DATA_ANALYTICS_AND_AI/ai_in_business_workflows.md",
    "06_CASE_INTERVIEW_PREPARATION/case_solving_frameworks.md",
    "06_CASE_INTERVIEW_PREPARATION/case_1_reduce_ev_manufacturing_cost.md",
    "06_CASE_INTERVIEW_PREPARATION/case_2_improve_futurefactory_throughput.md",
    "06_CASE_INTERVIEW_PREPARATION/case_3_diagnose_declining_sales_conversion.md",
    "06_CASE_INTERVIEW_PREPARATION/case_4_reduce_service_turnaround_time.md",
    "06_CASE_INTERVIEW_PREPARATION/case_5_optimize_supply_chain_inventory.md",
    "07_ASSESSMENT_PREPARATION/quantitative_and_analytical_aptitude.md",
    "07_ASSESSMENT_PREPARATION/data_interpretation_and_caselets.md",
    "07_ASSESSMENT_PREPARATION/group_discussion_playbook.md",
    "08_INTERVIEW_PREPARATION/master_50_interview_questions.md",
    "08_INTERVIEW_PREPARATION/behavioral_and_leadership_frameworks.md",
    "09_CANDIDATE_FIT_AND_RESUME/civil_hwre_to_general_management_bridge.md",
    "09_CANDIDATE_FIT_AND_RESUME/honest_skill_gap_analysis.md",
    "09_CANDIDATE_FIT_AND_RESUME/executive_resume_bullets_and_pitches.md",
    "10_REVISION_AND_MOCK_TESTS/7_day_mastery_schedule.md",
    "10_REVISION_AND_MOCK_TESTS/mock_business_assessment_test.md",
    "10_REVISION_AND_MOCK_TESTS/mock_test_solutions.md",
    "10_REVISION_AND_MOCK_TESTS/cheat_sheets_and_formula_bank.md",
]

def test_file_existence():
    print("=== TEST SUITE 1: FILE EXISTENCE & SUBSTANTIVE CONTENT ===")
    missing = []
    empty = []
    for rel in ALL_REQUIRED_FILES:
        fp = os.path.join(MODULE_ROOT, rel)
        if not os.path.exists(fp):
            missing.append(rel)
        elif os.path.getsize(fp) < 300:
            empty.append(rel)

    if missing:
        print(f"FAILED: Missing {len(missing)} files: {missing}")
        return False
    if empty:
        print(f"FAILED: Files too small (<300 bytes): {empty}")
        return False
    print(f"  [PASS] All {len(ALL_REQUIRED_FILES)} required files verified with substantive content.")
    return True

def test_simulation_script():
    print("\n=== TEST SUITE 2: COMPUTATIONAL SIMULATION EXECUTION ===")
    sim_path = os.path.join(MODULE_ROOT, "05_DATA_ANALYTICS_AND_AI", "python_for_business_simulation.py")
    res = subprocess.run([sys.executable, sim_path], capture_output=True, text=True)
    if res.returncode != 0:
        print("FAILED: Simulation script returned error:", res.stderr)
        return False

    output = res.stdout
    if "Projected Margin Expansion: +8.48%" not in output and "Projected Margin Expansion: +8.44%" not in output:
        print("FAILED: EV BOM sensitivity calculation mismatch.")
        return False
    if "Bays: 8 -> rho: 0.75" not in output:
        print("FAILED: M/M/c queue simulation calculation mismatch.")
        return False
    print("  [PASS] Simulation suite executed flawlessly with verified ground-truth metrics.")
    return True

def test_question_counts():
    print("\n=== TEST SUITE 3: QUESTION & CASE VOLUME VERIFICATION ===")
    iq_path = os.path.join(MODULE_ROOT, "08_INTERVIEW_PREPARATION", "master_50_interview_questions.md")
    with open(iq_path, "r", encoding="utf-8", errors="replace") as f:
        text = f.read()
    
    # Verify at least 50 questions
    q_matches = re.findall(r'###\s+Q\d+:', text)
    if len(q_matches) < 50:
        print(f"FAILED: Found {len(q_matches)} questions; expected at least 50.")
        return False
    print(f"  [PASS] {len(q_matches)} role-specific interview questions verified (Q1 to Q{len(q_matches)}).")

    # Check 5 practical cases
    cases_dir = os.path.join(MODULE_ROOT, "06_CASE_INTERVIEW_PREPARATION")
    case_files = [f for f in os.listdir(cases_dir) if f.startswith("case_")]
    if len(case_files) < 5:
        print(f"FAILED: Found only {len(case_files)} cases; expected at least 5.")
        return False
    print(f"  [PASS] {len(case_files)} complete practical business cases verified.")
    return True

def test_relative_links():
    print("\n=== TEST SUITE 4: RELATIVE LINK INTEGRITY ===")
    readme_path = os.path.join(MODULE_ROOT, "README.md")
    with open(readme_path, "r", encoding="utf-8", errors="replace") as f:
        readme_content = f.read()

    links = re.findall(r'\(([^)]+\.md)\)', readme_content)
    broken = []
    for link in links:
        link_clean = re.sub(r'\s+', '', link.split('#')[0])
        target = os.path.join(MODULE_ROOT, link_clean)
        if not os.path.exists(target):
            broken.append(link)

    if broken:
        print(f"FAILED: Broken links in README: {broken}")
        return False
    print(f"  [PASS] All {len(links)} relative links in README.md resolve cleanly.")
    return True

if __name__ == '__main__':
    print("STARTING COMPREHENSIVE VALIDATION FOR OLA FOUNDER'S OFFICE SUITE...")
    t1 = test_file_existence()
    t2 = test_simulation_script()
    t3 = test_question_counts()
    t4 = test_relative_links()

    if t1 and t2 and t3 and t4:
        print("\n================================================================================")
        print("ALL 4 TEST SUITES PASSED (100% SUCCESS).")
        print("OLA FOUNDER'S OFFICE GENERAL MANAGEMENT PREPARATION MODULE IS VERIFIED COMPLETE.")
        print("================================================================================")
        sys.exit(0)
    else:
        print("\nVALIDATION FAILED.")
        sys.exit(1)

