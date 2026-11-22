import os

STAGING = r"C:\Users\divya\DKS_Godrej_Staging"

# 1. Fix construction_materials_and_concrete_mcqs.md Q17 and Q20
p_mat = os.path.join(STAGING, "06_ASSESSMENT_PREPARATION", "technical_test", "construction_materials_and_concrete_mcqs.md")
with open(p_mat, "r", encoding="utf-8") as f:
    txt = f.read()

# Q17: replace "- [ ] 6 cubes" with "- [ ] 6 cubes (3 for 7-day, 3 for 28-day)"
txt = txt.replace("""### Q17. What is the standard requirement for minimum number of cube specimens per sampling batch as per IS 456?
- [ ] 2 cubes
- [ ] 3 cubes
- [ ] 6 cubes
- [ ] 12 cubes

**Correct Answer:** `3 for 7-day and 3 for 28-day (Total 6)`""",
"""### Q17. What is the standard requirement for minimum number of cube specimens per sampling batch as per IS 456?
- [ ] 2 cubes
- [ ] 3 cubes
- [ ] 6 cubes (3 for 7-day, 3 for 28-day)
- [ ] 12 cubes

**Correct Answer:** `6 cubes (3 for 7-day, 3 for 28-day)`""")

# Q20: replace "- [ ] Alkali-Aggregate Reaction (AAR)" with "- [ ] Alkali-Aggregate Reaction (AAR / ASR)"
txt = txt.replace("""- [ ] Carbonation
- [ ] Alkali-Aggregate Reaction (AAR)
- [ ] Ettringite formation
- [ ] Leaching

**Correct Answer:** `Alkali-Aggregate Reaction (AAR / ASR)`""",
"""- [ ] Carbonation
- [ ] Alkali-Aggregate Reaction (AAR / ASR)
- [ ] Ettringite formation
- [ ] Leaching

**Correct Answer:** `Alkali-Aggregate Reaction (AAR / ASR)`""")

with open(p_mat, "w", encoding="utf-8") as f:
    f.write(txt)
print("[OK] construction_materials_and_concrete_mcqs.md Q17 and Q20 updated.")

# 2. Fix construction_execution_mcqs.md Q18
p_exe = os.path.join(STAGING, "06_ASSESSMENT_PREPARATION", "technical_test", "construction_execution_mcqs.md")
with open(p_exe, "r", encoding="utf-8") as f:
    txt = f.read()

txt = txt.replace("""- [ ] Rich cement mortar
- [ ] Compressible PU foam
- [ ] Solid concrete bricks
- [ ] Timber wedges

**Correct Answer:** `Compressible polyurethane (PU) foam or rockwool`""",
"""- [ ] Rich cement mortar
- [ ] Compressible polyurethane (PU) foam or rockwool
- [ ] Solid concrete bricks
- [ ] Timber wedges

**Correct Answer:** `Compressible polyurethane (PU) foam or rockwool`""")

with open(p_exe, "w", encoding="utf-8") as f:
    f.write(txt)
print("[OK] construction_execution_mcqs.md Q18 updated.")
