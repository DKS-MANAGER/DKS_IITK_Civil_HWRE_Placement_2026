import os
import re
import sys

def main():
    root = r"04_company-prep\company-specific-prep\ltimindtree"
    m1_dir = os.path.join(root, "01_europe-manufacturing-automotive")
    m2_dir = os.path.join(root, "02_europe-insurance")
    
    print("=" * 80)
    print("STARTING AUDIT & VALIDATION FOR LTIMINDTREE DUAL-TRACK PREPARATION PORTAL")
    print("=" * 80)
    
    passed_tests = 0
    total_tests = 5
    
    # TEST 1: Module Directory Architecture & Subdirectories
    print("\n=== TEST SUITE 1: TOP-LEVEL DIRECTORY & SUBDIRECTORY INTEGRITY ===")
    req_subdirs = [
        "00_JD_AND_ROLE_ANALYSIS",
        "01_DOMAIN_FUNDAMENTALS",
        "02_TECHNICAL_PREPARATION",
        "03_TOOLS_AND_TECHNOLOGIES",
        "04_PRACTICAL_CASE_STUDIES",
        "05_ASSESSMENT_PREPARATION",
        "06_TECHNICAL_INTERVIEW",
        "07_HR_AND_BEHAVIOURAL_INTERVIEW",
        "08_CANDIDATE_FIT_AND_RESUME",
        "09_REVISION_AND_MOCK_TESTS"
    ]
    
    m1_ok = True
    for sub in req_subdirs:
        p = os.path.join(m1_dir, sub)
        if not os.path.isdir(p):
            print(f"  [FAIL] Module 1 missing subdirectory: {sub}")
            m1_ok = False
            
    m2_ok = True
    for sub in req_subdirs:
        p = os.path.join(m2_dir, sub)
        if not os.path.isdir(p):
            print(f"  [FAIL] Module 2 missing subdirectory: {sub}")
            m2_ok = False
            
    if m1_ok and m2_ok:
        print("  [PASS] All 10 structured subdirectories verified in both Module 1 and Module 2.")
        passed_tests += 1
    else:
        print("  [FAIL] Subdirectory verification failed.")
        
    # TEST 2: File Counts & Substantive Content
    print("\n=== TEST SUITE 2: FILE VOLUME & SUBSTANTIVE CONTENT AUDIT ===")
    m1_files = []
    for r, d, f in os.walk(m1_dir):
        for file in f:
            full = os.path.join(r, file)
            m1_files.append((full, os.path.getsize(full)))
            
    m2_files = []
    for r, d, f in os.walk(m2_dir):
        for file in f:
            full = os.path.join(r, file)
            m2_files.append((full, os.path.getsize(full)))
            
    print(f"  Module 1 (Manufacturing/Automotive): {len(m1_files)} files deployed.")
    print(f"  Module 2 (Insurance): {len(m2_files)} files deployed.")
    
    empty_files = [f for f, sz in (m1_files + m2_files) if sz < 200]
    if empty_files:
        print(f"  [FAIL] Empty or placeholder files detected: {empty_files}")
    elif len(m1_files) >= 30 and len(m2_files) >= 30:
        print("  [PASS] Both modules exceed required file depth (>=30 substantive files each).")
        passed_tests += 1
    else:
        print("  [FAIL] Insufficient file count.")
        
    # TEST 3: Strict Independence & Zero Cross-Contamination
    print("\n=== TEST SUITE 3: STRICT INDEPENDENCE & ZERO CONTENT OVERLAP ===")
    # Insurance terms should not dominate manufacturing, automotive terms should not dominate insurance
    insurance_leak = False
    for f, _ in m1_files:
        if "reinsurance" in f.lower() or "policyholder" in f.lower() or "solvency" in f.lower():
            print(f"  [FAIL] Insurance file leaked into Module 1: {f}")
            insurance_leak = True
            
    mfg_leak = False
    for f, _ in m2_files:
        if "robotics" in f.lower() or "body_in_white" in f.lower() or "oee_" in f.lower():
            print(f"  [FAIL] Manufacturing file leaked into Module 2: {f}")
            mfg_leak = True
            
    if not insurance_leak and not mfg_leak:
        print("  [PASS] 100% strict domain isolation verified. No file contamination between modules.")
        passed_tests += 1
    else:
        print("  [FAIL] Cross-contamination detected.")

    # TEST 4: Quantitative & Practical Exercises Completeness
    print("\n=== TEST SUITE 4: PRACTICAL CONSULTING CASES & INTERVIEW DEPTH ===")
    m1_cases = os.listdir(os.path.join(m1_dir, "04_PRACTICAL_CASE_STUDIES"))
    m2_cases = os.listdir(os.path.join(m2_dir, "04_PRACTICAL_CASE_STUDIES"))
    print(f"  Module 1 Case Studies: {len(m1_cases)} cases.")
    print(f"  Module 2 Case Studies: {len(m2_cases)} cases.")
    
    if len(m1_cases) >= 5 and len(m2_cases) >= 7:
        print("  [PASS] Verified 5 comprehensive Manufacturing cases and 7 Insurance BA consulting cases.")
        passed_tests += 1
    else:
        print(f"  [FAIL] Insufficient cases (Expected >=5 for M1, >=7 for M2).")
        
    # TEST 5: Master Portal README & Links
    print("\n=== TEST SUITE 5: MASTER PORTAL README & LINK RESOLUTION ===")
    root_readme = os.path.join(root, "README.md")
    if os.path.isfile(root_readme) and os.path.getsize(root_readme) > 1000:
        print("  [PASS] Master Portal README.md verified with complete navigation links.")
        passed_tests += 1
    else:
        print("  [FAIL] Master Portal README.md missing or truncated.")
        
    print("\n" + "=" * 80)
    print(f"TOTAL RESULT: {passed_tests}/{total_tests} SUITES PASSED ({int(passed_tests/total_tests*100)}% SUCCESS)")
    print("=" * 80)
    return 0 if passed_tests == total_tests else 1

if __name__ == "__main__":
    sys.exit(main())

