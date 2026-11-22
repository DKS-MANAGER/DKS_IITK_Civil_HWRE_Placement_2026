import os
import re

STAGING = r"C:\Users\divya\DKS_Godrej_Staging"

mcq_files = [
    "06_ASSESSMENT_PREPARATION/technical_test/construction_materials_and_concrete_mcqs.md",
    "06_ASSESSMENT_PREPARATION/technical_test/rcc_and_structural_mcqs.md",
    "06_ASSESSMENT_PREPARATION/technical_test/construction_execution_mcqs.md",
    "06_ASSESSMENT_PREPARATION/technical_test/qaqc_mcqs.md",
    "06_ASSESSMENT_PREPARATION/technical_test/project_planning_cpm_mcqs.md",
    "06_ASSESSMENT_PREPARATION/technical_test/quantity_surveying_boq_mcqs.md",
    "06_ASSESSMENT_PREPARATION/technical_test/site_safety_mcqs.md"
]

mismatches = []
for rel in mcq_files:
    fp = os.path.join(STAGING, rel)
    with open(fp, "r", encoding="utf-8") as f:
        text = f.read()
    
    blocks = re.findall(r'(### Q\d+[\.:].+?)(?=### Q|\Z)', text, re.S)
    for b in blocks:
        q_num = re.search(r'### Q(\d+)', b).group(1)
        ans_m = re.search(r'\*\*Correct Answer:\*\*\s*`?([^`\n]+)`?', b)
        if not ans_m:
            mismatches.append((rel, q_num, "NO_ANSWER", []))
            continue
        ans = ans_m.group(1).strip()
        
        opts = [o.strip() for o in re.findall(r'- \[[ xX]?\]\s*(.+)', b)]
        if len(opts) != 4:
            mismatches.append((rel, q_num, f"OPTS_COUNT_{len(opts)}", opts))
            continue
        
        matched = False
        for o in opts:
            if ans.lower() == o.lower() or ans.lower() in o.lower() or o.lower() in ans.lower():
                matched = True
                break
        if not matched:
            mismatches.append((rel, q_num, ans, opts))

print(f"Total mismatches found: {len(mismatches)}")
for m in mismatches:
    print(f"[{m[0]} Q{m[1]}] Ans: '{m[2]}' | Opts: {m[3]}")
