import os
import re

MODULE_ROOT = r"04_company-prep/company-specific-prep/godrej-properties-assistant-manager-civil-execution"

for fn in ["06_ASSESSMENT_PREPARATION/mock_tests/mock_test_2.md",
           "06_ASSESSMENT_PREPARATION/answer_keys/mock_test_2_solutions.md",
           "06_ASSESSMENT_PREPARATION/technical_test/qaqc_mcqs.md"]:
    fp = os.path.join(MODULE_ROOT, fn)
    with open(fp, "r", encoding="utf-8") as f:
        text = f.read()
    
    matches = re.findall(r'(### Q(?:25|26|27|28|5|6|7|8)[\.:].+?)(?=### Q|\Z)', text, re.S)
    print(f"=== {fn} ===")
    for m in matches:
        if "Table 11" in m or "sampling" in m.lower():
            print(m.strip()[:400])
            print("-" * 40)
