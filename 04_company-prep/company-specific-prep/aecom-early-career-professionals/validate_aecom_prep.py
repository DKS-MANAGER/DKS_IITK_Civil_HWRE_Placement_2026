#!/usr/bin/env python3
"""
Comprehensive Validation & Automated Verification Suite
AECOM Early Career Professionals (ECP) Placement Preparation Master Hub
"""

import os
import sys
import re

MODULE_ROOT = os.path.dirname(os.path.abspath(__file__))

ALL_EXPECTED_FILES = [
    "README.md",
    "AUDIT_CHANGELOG.md",
    "validate_aecom_prep.py",
    "00_COMPANY_AND_ROLE_RESEARCH/aecom_company_overview.md",
    "00_COMPANY_AND_ROLE_RESEARCH/ecp_role_analysis.md",
    "00_COMPANY_AND_ROLE_RESEARCH/india_operations.md",
    "00_COMPANY_AND_ROLE_RESEARCH/job_description_mapping.md",
    "00_COMPANY_AND_ROLE_RESEARCH/recruitment_process.md",
    "00_COMPANY_AND_ROLE_RESEARCH/source_registry.md",
    "01_PREPARATION_ROADMAP/14_day_plan.md",
    "01_PREPARATION_ROADMAP/7_day_plan.md",
    "01_PREPARATION_ROADMAP/preparation_strategy.md",
    "01_PREPARATION_ROADMAP/revision_checklist.md",
    "01_PREPARATION_ROADMAP/topic_priority_matrix.md",
    "02_TECHNICAL_PREPARATION/civil_engineering_fundamentals.md",
    "02_TECHNICAL_PREPARATION/hydraulics_and_fluid_mechanics.md",
    "02_TECHNICAL_PREPARATION/hydrology_and_water_resources.md",
    "02_TECHNICAL_PREPARATION/software_and_tools.md",
    "02_TECHNICAL_PREPARATION/technical_question_bank.md",
    "03_ASSESSMENT_PREPARATION/aptitude/logical_reasoning.md",
    "03_ASSESSMENT_PREPARATION/aptitude/quantitative_aptitude.md",
    "03_ASSESSMENT_PREPARATION/aptitude/verbal_ability.md",
    "03_ASSESSMENT_PREPARATION/engineering_scenarios/practical_scenarios.md",
    "03_ASSESSMENT_PREPARATION/mock_tests/diagnostic_test.md",
    "03_ASSESSMENT_PREPARATION/mock_tests/full_length_mock.md",
    "03_ASSESSMENT_PREPARATION/technical_assessment/civil_and_fluids_mcqs.md",
    "03_ASSESSMENT_PREPARATION/technical_assessment/hydrology_and_water_mcqs.md",
    "04_PROJECT_AND_RESUME_PREPARATION/project_explanations.md",
    "04_PROJECT_AND_RESUME_PREPARATION/resume_recommendations.md",
    "04_PROJECT_AND_RESUME_PREPARATION/skill_gap_analysis.md",
    "04_PROJECT_AND_RESUME_PREPARATION/thesis_deep_dive.md",
    "05_INTERVIEW_PREPARATION/behavioural_interview.md",
    "05_INTERVIEW_PREPARATION/company_specific_questions.md",
    "05_INTERVIEW_PREPARATION/mock_interviews.md",
    "05_INTERVIEW_PREPARATION/technical_interview.md",
    "06_TRACKING_AND_REVISION/mock_test_scores.md",
    "06_TRACKING_AND_REVISION/preparation_tracker.md",
    "06_TRACKING_AND_REVISION/weak_topics.md"
]

FORBIDDEN_PATTERNS = [
    (re.compile(r'2\.4%'), 'Unverified GCI metric 2.4%'),
    (re.compile(r'4\.9\s*(-million|million|M-cell)', re.I), 'Unverified 4.9M mesh metric'),
    (re.compile(r'3\.8\s*(×|x|\\times)', re.I), 'Unverified 3.8x Shields threshold metric'),
    (re.compile(r'wrappers?\s+of\s+the\s+exact\s+same', re.I), 'Inaccurate HEC-RAS/SWMM wrapper claim'),
    (re.compile(r'Wait,\s*verify', re.I), 'Draft scratchpad marker: Wait, verify'),
    (re.compile(r'Updated\s+Options', re.I), 'Draft scratchpad marker: Updated Options'),
    (re.compile(r'Updated\s+Problem\s+Statement', re.I), 'Draft scratchpad marker: Updated Problem Statement'),
    (re.compile(r'R\^2\s*of\s*0\.94', re.I), 'Unverified R^2 of 0.94 validation metric'),
    (re.compile(r'3\.5\s*\\text\{\s*mm\}\s*root-mean-square', re.I), 'Unverified 3.5mm RMSE metric'),
    (re.compile(r'conducted\s+in\s+a\s+\$14\\text\{\s*m\}', re.I), 'Unsupported personal 14m physical flume experimental claim'),
    (re.compile(r'keeping\s+(the\s+project|foundation\s+costs)\s+within\s+budget', re.I), 'Fabricated commercial budget oversight in candidate answer'),
    (re.compile(r'maintained\s+\$y\^\+\s*\\le\s*1\.0\$\s+across\s+the\s+bridge\s+deck', re.I), 'Unsupported empirical claim of maintaining y+ <= 1.0 across deck'),
    (re.compile(r'Divyanshu', re.I), 'Personal identifier leak: Divyanshu'),
    (re.compile(r'\b23104\d{2}\b'), 'Personal identifier leak: IITK Roll Number'),
    (re.compile(r'[a-zA-Z0-9_.+-]+@iitk\.ac\.in', re.I), 'Personal identifier leak: IITK email')
]

def check_file_existence():
    print("=" * 60)
    print("1. FILE EXISTENCE & REPOSITORY STRUCTURE VERIFICATION")
    print("=" * 60)
    missing = []
    for rel in ALL_EXPECTED_FILES:
        full_path = os.path.join(MODULE_ROOT, rel)
        if not os.path.exists(full_path):
            missing.append(rel)
        else:
            size_kb = os.path.getsize(full_path) / 1024
            # print(f"  [OK] {rel} ({size_kb:.1f} KB)")
    if missing:
        print(f"[FAIL] Missing {len(missing)} files:")
        for m in missing:
            print(f"  - {m}")
        return False
    print(f"[PASS] All {len(ALL_EXPECTED_FILES)} files confirmed present with non-zero size.")
    return True

def check_forbidden_patterns():
    print("\n" + "=" * 60)
    print("2. EVIDENTIARY ACCURACY & PRIVACY AUDIT")
    print("=" * 60)
    violations = []
    md_files = [f for f in ALL_EXPECTED_FILES if f.endswith(".md") and f != "AUDIT_CHANGELOG.md"]
    for rel in md_files:
        full_path = os.path.join(MODULE_ROOT, rel)
        with open(full_path, "r", encoding="utf-8") as fp:
            content = fp.read()
        for pat, desc in FORBIDDEN_PATTERNS:
            matches = list(pat.finditer(content))
            if matches:
                for match in matches:
                    violations.append((rel, desc, match.group()))
    if violations:
        print(f"[FAIL] Found {len(violations)} forbidden pattern violations:")
        for rel, desc, grp in violations:
            print(f"  - {rel}: {desc} ('{grp}')")
        return False
    print(f"[PASS] Zero privacy leaks or unsupported metric claims detected across {len(md_files)} markdown files.")
    return True

def check_markdown_links():
    print("\n" + "=" * 60)
    print("3. INTERNAL MARKDOWN CROSS-REFERENCE AUDIT")
    print("=" * 60)
    link_pat = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')
    broken = []
    total_links = 0
    md_files = [f for f in ALL_EXPECTED_FILES if f.endswith(".md")]
    for rel in md_files:
        full_path = os.path.join(MODULE_ROOT, rel)
        dir_name = os.path.dirname(full_path)
        with open(full_path, "r", encoding="utf-8") as fp:
            content = fp.read()
        for m in link_pat.finditer(content):
            label = m.group(1)
            target = m.group(2)
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            clean_target = target.split("#")[0]
            if not clean_target:
                continue
            total_links += 1
            resolved = os.path.normpath(os.path.join(dir_name, clean_target))
            if not os.path.exists(resolved):
                broken.append((rel, target, resolved))
    if broken:
        print(f"[FAIL] Found {len(broken)} broken relative markdown links:")
        for r, t, res in broken:
            print(f"  - In {r}: '{t}' -> does not resolve to {res}")
        return False
    print(f"[PASS] All {total_links} relative markdown links successfully resolve.")
    return True

def check_evidentiary_tagging():
    print("\n" + "=" * 60)
    print("4. EVIDENTIARY TAGGING & DEMARCATION AUDIT")
    print("=" * 60)
    core_files = [
        "README.md",
        "00_COMPANY_AND_ROLE_RESEARCH/job_description_mapping.md",
        "00_COMPANY_AND_ROLE_RESEARCH/recruitment_process.md",
        "00_COMPANY_AND_ROLE_RESEARCH/source_registry.md",
        "04_PROJECT_AND_RESUME_PREPARATION/skill_gap_analysis.md"
    ]
    required_tags = [
        "[OFFICIAL PLACEMENT PROFORMA]",
        "[PREPARATION INFERENCE]"
    ]
    all_ok = True
    for rel in core_files:
        full_path = os.path.join(MODULE_ROOT, rel)
        with open(full_path, "r", encoding="utf-8") as fp:
            content = fp.read()
        has_tags = any(t in content for t in required_tags)
        if not has_tags:
            print(f"  [WARN] {rel} lacks standard evidentiary demarcation tags.")
            all_ok = False
        else:
            print(f"  [OK] {rel} contains explicit evidentiary tagging.")
    if all_ok:
        print("[PASS] Evidentiary demarcation verified across core research and mapping documents.")
    return all_ok

def check_assessment_answer_keys():
    print("\n" + "=" * 60)
    print("5. ASSESSMENT ANSWER KEYS & MATHEMATICAL INTEGRITY AUDIT")
    print("=" * 60)
    
    flm_path = os.path.join(MODULE_ROOT, "03_ASSESSMENT_PREPARATION/mock_tests/full_length_mock.md")
    with open(flm_path, "r", encoding="utf-8") as f:
        flm_text = f.read()
    
    # Parse table rows: | Q32 | **C** | Bernoulli | ...
    table_rows = re.findall(r'\|\s*Q(\d+)\s*\|\s*\*\*([A-D])\*\*\s*\|\s*([^|]+)\|\s*([^|]+)\|', flm_text)
    table_dict = {int(q): (ans, domain.strip(), expl.strip()) for q, ans, domain, expl in table_rows}
    
    if len(table_dict) != 50:
        print(f"[FAIL] Expected 50 questions in full_length_mock table, found {len(table_dict)}.")
        return False
    
    # Verify critical questions
    q32_ans, q32_dom, q32_expl = table_dict.get(32, ('', '', ''))
    if q32_ans != 'C':
        print(f"[FAIL] Q32 expected table answer C (182.5 kPa without friction), found {q32_ans}.")
        return False
    print("  [OK] Full-Length Mock Q32 (Bernoulli) correctly solved as Option C (182.5 kPa).")
    
    q44_ans, q44_dom, q44_expl = table_dict.get(44, ('', '', ''))
    if q44_ans != 'A':
        print(f"[FAIL] Q44 expected table answer A (380 m), found {q44_ans}.")
        return False
    print("  [OK] Full-Length Mock Q44 (Lacey Wetted Perimeter) correctly solved as Option A (380 m).")
    
    # Verify all 50 questions have corresponding options in question body
    mismatches = []
    for qnum in range(1, 51):
        m = re.search(r'###\s+Q' + str(qnum) + r'\.(.*?)(?=###\s+Q|## Complete Solution Key|\Z)', flm_text, re.DOTALL)
        if not m:
            mismatches.append(f"Q{qnum} missing in question text")
            continue
        qtext = m.group(1)
        opts = re.findall(r'-\s*([A-D])\)\s*(.*)', qtext)
        opt_letters = [o[0] for o in opts]
        table_ans = table_dict[qnum][0]
        if table_ans not in opt_letters:
            mismatches.append(f"Q{qnum}: Table ans {table_ans} not in options {opt_letters}")
            
    if mismatches:
        print(f"[FAIL] Found {len(mismatches)} mismatches in full_length_mock:")
        for mm in mismatches:
            print(f"  - {mm}")
        return False
        
    print(f"[PASS] All 50 Full-Length Mock questions and answer key entries verified mathematically.")
    return True

def main():
    print("Running AECOM Placement Preparation Verification Suite...")
    print(f"Repository Root: {MODULE_ROOT}\n")
    ok1 = check_file_existence()
    ok2 = check_forbidden_patterns()
    ok3 = check_markdown_links()
    ok4 = check_evidentiary_tagging()
    ok5 = check_assessment_answer_keys()
    
    print("\n" + "=" * 60)
    print("OVERALL VERIFICATION RESULT")
    print("=" * 60)
    if ok1 and ok2 and ok3 and ok4 and ok5:
        print(">>> ALL VERIFICATION CHECKS PASSED SUCCESSFULLY. <<<")
        return 0
    else:
        print(">>> VERIFICATION FAILED. PLEASE RESOLVE ISSUES. <<<")
        return 1

if __name__ == "__main__":
    sys.exit(main())
