import os
import re

STAGING = r"C:\Users\divya\DKS_Godrej_Staging"
p = os.path.join(STAGING, "06_ASSESSMENT_PREPARATION/aptitude/quantitative_and_construction_aptitude.md")
with open(p, "r", encoding="utf-8") as f:
    text = f.read()

blocks = re.findall(r'(### Q\d+[\.:].+?)(?=### Q|\Z)', text, re.S)
print(f"Checking quantitative_and_construction_aptitude.md: {len(blocks)} questions...")
for b in blocks:
    q_num = re.search(r'### Q(\d+)', b).group(1)
    ans_m = re.search(r'\*\*Correct Answer:\*\*\s*`?([^`\n]+)`?', b)
    if not ans_m:
        ans_m = re.search(r'\*\*Answer:\*\*\s*`?([^`\n]+)`?', b)
    if not ans_m:
        print(f"Q{q_num}: NO ANSWER")
        continue
    ans = ans_m.group(1).strip()
    opts = [o.strip() for o in re.findall(r'- \[[ xX]?\]\s*(.+)', b)]
    matched = any(ans.lower() in o.lower() or o.lower() in ans.lower() for o in opts)
    if not matched:
        print(f"Q{q_num}: Ans '{ans}' not in opts {opts}")
