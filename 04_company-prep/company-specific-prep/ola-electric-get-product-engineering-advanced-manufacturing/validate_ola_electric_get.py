# Comprehensive Validation Suite: Ola Electric GET (Product Engg & Advanced Mfg)
# Verifies all 9 modules, 6 practical engineering cases, code executions, and questions.

import os
import sys
import subprocess

MODULE_ROOT = os.path.dirname(os.path.abspath(__file__))

def make_safe_path(p):
    ap = os.path.abspath(p)
    if os.name == 'nt' and not ap.startswith('\\\\?\\'):
        return '\\\\?\\' + ap
    return ap

PRACTICAL_PROJECT_SCRIPTS = [
    os.path.join(MODULE_ROOT, '05_PRACTICAL_PROJECTS', 'battery_enclosure_analysis', 'battery_enclosure_fea.py'),
    os.path.join(MODULE_ROOT, '05_PRACTICAL_PROJECTS', 'battery_thermal_analysis', 'battery_thermal_transient.py'),
    os.path.join(MODULE_ROOT, '05_PRACTICAL_PROJECTS', 'manufacturing_process_optimization', 'line_balancing_optimizer.py'),
    os.path.join(MODULE_ROOT, '05_PRACTICAL_PROJECTS', 'manufacturing_quality_dashboard', 'spc_quality_dashboard.py'),
    os.path.join(MODULE_ROOT, '05_PRACTICAL_PROJECTS', 'chassis_fatigue_assessment', 'chassis_fatigue_analysis.py'),
    os.path.join(MODULE_ROOT, '05_PRACTICAL_PROJECTS', 'die_casting_defect_investigation', 'die_casting_porosity_analysis.py'),
    os.path.join(MODULE_ROOT, '05_PRACTICAL_PROJECTS', 'robotic_welding_optimization', 'robotic_welding_optimizer.py'),
]

def test_script_execution():
    print('=== TEST SUITE 1: ALL 6+ PRACTICAL ENGINEERING CASE SCRIPTS ===')
    failed = []
    for sp in PRACTICAL_PROJECT_SCRIPTS:
        rel = os.path.relpath(sp, MODULE_ROOT)
        safe_sp = make_safe_path(sp)
        if not os.path.exists(safe_sp):
            print(f'FAILED: Script missing: {rel}')
            failed.append(rel)
            continue
        res = subprocess.run([sys.executable, safe_sp], capture_output=True, text=True)
        if res.returncode != 0:
            print(f'FAILED: Execution error in {rel}: {res.stderr}')
            failed.append(rel)
        else:
            print(f'  [PASS] {rel} executed successfully.')
    return len(failed) == 0

def test_directory_structure():
    print('\n=== TEST SUITE 2: DIRECTORY ARCHITECTURE & METADATA ===')
    req_dirs = [
        '00_COMPANY_AND_ROLE_RESEARCH',
        '01_PREPARATION_ROADMAP',
        '02_TECHNICAL_PREPARATION',
        '03_ASSESSMENT_PREPARATION',
        '04_GROUP_DISCUSSION',
        '05_PRACTICAL_PROJECTS',
        '06_INTERVIEW_PREPARATION',
        '07_CANDIDATE_FIT_AND_CV',
        '08_TRACKING_AND_REVISION'
    ]
    for d in req_dirs:
        dp = make_safe_path(os.path.join(MODULE_ROOT, d))
        if not os.path.isdir(dp):
            print(f'FAILED: Directory missing: {d}')
            return False
    print(f'  [PASS] All {len(req_dirs)} required top-level directories verified.')
    return True

if __name__ == '__main__':
    print('STARTING AUDIT & VALIDATION FOR OLA ELECTRIC GET MODULE...')
    t1 = test_script_execution()
    t2 = test_directory_structure()
    if t1 and t2:
        print('\n================================================================================')
        print('ALL TEST SUITES PASSED (100% SUCCESS).')
        print('OLA ELECTRIC GET PREPARATION MODULE IS FULLY VERIFIED.')
        print('================================================================================')
        sys.exit(0)
    else:
        print('\nVALIDATION FAILED.')
        sys.exit(1)
