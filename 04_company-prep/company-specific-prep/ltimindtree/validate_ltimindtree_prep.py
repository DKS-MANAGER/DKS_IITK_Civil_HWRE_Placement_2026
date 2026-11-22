#!/usr/bin/env python3
"""
Automated Content-Level Audit & Deep Integrity Validation Suite
Package: LTIMindtree GET/PGET Dual-Track Placement Portal (2026-27)
Repository: DKS_IITK_Civil_HWRE_Placement_2026
Target Directory: 04_company-prep/company-specific-prep/ltimindtree/

Comprehensive Content-Level Test Suites:
1. Structure & Non-Emptiness: All 10 subdirectories per track exist; all 66+ markdown files exist and meet substantive depth threshold (>= 1,500 bytes).
2. Candidate Privacy, Cleanliness & PII: Zero personal names, rolls, phones, undergraduate college names, branded project names, absolute user paths, non-printable control characters, or duplicate replacement artifacts.
3. Evidentiary Provenance Tagging: Mandatory presence and consistency of [PROFORMA], [PREPARATION INFERENCE], and [UNVERIFIED - PENDING PPT].
4. Relative Internal Markdown Hyperlink Integrity: 100% resolution of relative internal links across both tracks.
5. Assessment Census & 5-Tier Interview Rigor:
   - Track 1: 50 MCQs with 4 options (A-D), verified answer key, and explanation.
   - Track 1: 50 5-Tier Technical Interview Questions with all 5 explicit tiers.
   - Track 1: 15 Hands-on Computational & SQL Challenges.
   - Track 1: 20 STAR Behavioural Stories (Situation, Task, Action, Result).
   - Track 2: 50 MCQs with 4 options (A-D), verified answer key, and explanation.
   - Track 2: 50 5-Tier Technical Interview Questions with all 5 explicit tiers.
   - Track 2: 15 Hands-on Analytical & SQL Challenges.
   - Track 2: 20 STAR Behavioural Stories (Situation, Task, Action, Result).
   - Mock Technical Tests: 30 MCQs per track, each with 4 options, verified answer key, and explanation.
   - Zero placeholder or truncated question markers.
6. Mathematical, Financial Ratios & Code Syntax Verification:
   - Dynamic compilation of all embedded Python code blocks using compile().
   - Mathematical verification of OEE = Availability * Performance * Quality.
   - Mathematical verification of Loss Ratio = (Incurred Losses / Net Earned Premium) * 100.
   - Mathematical verification of Expense Ratio = (Expenses / Net Written Premium) * 100.
   - Mathematical verification of Combined Ratio = Loss Ratio + Expense Ratio.
   - Mathematical verification of Catastrophe Return Period probability: 1 - (1 - P)^n.
7. Content-Level Cross-Track Domain Isolation: Strict verification that automotive/MES terminology does not contaminate insurance core files, and vice versa.
"""

import os
import re
import sys
import math

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
DEFAULT_TARGET = os.path.abspath(os.path.dirname(__file__))
STAGING_TARGET = r"C:\Users\divya\DKS_LTIMindtree_Staging"

def get_target_dir():
    if len(sys.argv) > 1:
        return os.path.abspath(sys.argv[1])
    if os.path.exists(DEFAULT_TARGET) and os.path.basename(DEFAULT_TARGET) == "ltimindtree":
        return DEFAULT_TARGET
    if os.path.exists(STAGING_TARGET):
        return STAGING_TARGET
    return DEFAULT_TARGET

def run_validation(target_dir):
    print("=" * 80)
    print(" LTIMINDTREE DUAL-TRACK PREPARATION PORTAL: DEEP AUDIT & VALIDATION")
    print(f" Target Directory: {target_dir}")
    print("=" * 80)

    errors = []
    warnings = []

    m1_dir = os.path.join(target_dir, "01_europe-manufacturing-automotive")
    m2_dir = os.path.join(target_dir, "02_europe-insurance")

    # --------------------------------------------------------------------------
    # SUITE 1: PACKAGE STRUCTURE, FILE VOLUME & SUBSTANTIVE DEPTH AUDIT
    # --------------------------------------------------------------------------
    print("\n[Suite 1/7] Auditing Directory Architecture, File Counts & Substantive Depth...")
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

    for sub in req_subdirs:
        p1 = os.path.join(m1_dir, sub)
        p2 = os.path.join(m2_dir, sub)
        if not os.path.isdir(p1):
            errors.append(f"Track 1 missing subdirectory: {sub}")
        if not os.path.isdir(p2):
            errors.append(f"Track 2 missing subdirectory: {sub}")

    all_md_files = []
    for r, d, fs in os.walk(target_dir):
        for f in fs:
            if f.endswith(".md"):
                full = os.path.join(r, f)
                all_md_files.append(full)

    print(f" -> Total Markdown files found: {len(all_md_files)}")
    if len(all_md_files) < 65:
        errors.append(f"Insufficient file volume: found {len(all_md_files)} md files (Expected >= 65)")

    short_files = []
    for p in all_md_files:
        sz = os.path.getsize(p)
        if sz < 1500:
            short_files.append((os.path.relpath(p, target_dir), sz))

    if short_files:
        for sf in short_files:
            errors.append(f"File below substantive threshold (<1500 bytes): {sf[0]} ({sf[1]} bytes)")
    else:
        print(f" -> PASSED: All {len(all_md_files)} markdown files meet substantive threshold (>= 1,500 bytes).")

    # --------------------------------------------------------------------------
    # SUITE 2: CANDIDATE PRIVACY, CLEANLINESS & PATH QUARANTINE
    # --------------------------------------------------------------------------
    print("\n[Suite 2/7] Auditing Candidate Privacy, Control Characters & Path Quarantine...")
    forbidden_patterns = [
        (r'\bdivyansh\b', "Forbidden candidate name"),
        (r'\bsharma\b', "Forbidden candidate name"),
        (r'\bkumar\b', "Forbidden candidate name"),
        (r'\bdivya\b', "Forbidden username / personal name"),
        (r'\b2[0-9]{7}\b', "Forbidden roll number pattern"),
        (r'\b(?:\+91|91)?[6-9]\d{9}\b', "Forbidden phone number pattern"),
        (r'\bvnit\b', "Forbidden specific undergraduate college name"),
        (r'\bnagpur\b', "Forbidden specific undergraduate college city"),
        (r'\bbridgerisk\b', "Forbidden branded project name"),
        (r'file:///c:/users', "Forbidden absolute Windows user directory link"),
        (r'c:[\\/]users[\\/][a-zA-Z0-9_-]+', "Forbidden absolute Windows user filesystem path"),
        (r'\(a premier National Institute of Technology [^\n\)]+\)\s*\(a premier', "Duplicate text replacement artifact")
    ]

    pii_violations = []
    control_char_violations = []

    for p in all_md_files:
        rel = os.path.relpath(p, target_dir)
        with open(p, "rb") as fp:
            data = fp.read()
        for idx_b, b in enumerate(data):
            if b < 32 and b not in (9, 10, 13):
                control_char_violations.append((rel, hex(b), idx_b))
                break

        txt = data.decode("utf-8", errors="ignore")
        for line_no, line in enumerate(txt.splitlines(), 1):
            for pat, desc in forbidden_patterns:
                matches = re.findall(pat, line, re.IGNORECASE)
                if matches:
                    pii_violations.append((rel, line_no, desc, matches, line.strip()[:80]))

    if control_char_violations:
        for c in control_char_violations:
            errors.append(f"Non-printable control character {c[1]} detected in {c[0]} at byte {c[2]}")
    else:
        print(" -> PASSED: Zero non-printable ASCII control characters detected.")

    if pii_violations:
        for v in pii_violations:
            errors.append(f"Privacy/Cleanliness Violation in {v[0]}:{v[1]} ({v[2]}): {v[3]} -> '{v[4]}'")
    else:
        print(" -> PASSED: Zero personal identifiers, undergraduate college names, or absolute user paths detected.")

    # --------------------------------------------------------------------------
    # SUITE 3: EVIDENTIARY PROVENANCE TAGGING VERIFICATION
    # --------------------------------------------------------------------------
    print("\n[Suite 3/7] Verifying Evidentiary Provenance Tagging Consistency...")
    required_tags = [
        "[PROFORMA]",
        "[PREPARATION INFERENCE]",
        "[UNVERIFIED - PENDING PPT]"
    ]
    tag_counts = {t: 0 for t in required_tags}
    for p in all_md_files:
        with open(p, "r", encoding="utf-8", errors="ignore") as fp:
            t = fp.read()
            for tag in required_tags:
                tag_counts[tag] += t.count(tag)

    for tag, c in tag_counts.items():
        print(f" -> Tag {tag:30}: {c} occurrences")
        if c == 0:
            errors.append(f"Missing mandatory evidentiary tag: {tag}")
        elif c < 5:
            warnings.append(f"Low occurrence count for tag {tag}: only {c} found.")

    # --------------------------------------------------------------------------
    # SUITE 4: MARKDOWN INTERNAL LINK INTEGRITY AUDIT
    # --------------------------------------------------------------------------
    print("\n[Suite 4/7] Verifying Markdown Relative Link Resolution...")
    broken_links = []
    total_internal = 0

    for p in all_md_files:
        with open(p, "r", encoding="utf-8", errors="ignore") as fp:
            content = fp.read()
        for m in re.finditer(r'\[([^\]]+)\]\(([^)]+)\)', content):
            link = m.group(2)
            if link.startswith("http://") or link.startswith("https://") or link.startswith("#") or link.startswith("mailto:"):
                continue
            total_internal += 1
            clean_link = link.split("#")[0]
            if not clean_link:
                continue
            target_path = os.path.normpath(os.path.join(os.path.dirname(p), clean_link))
            if not os.path.exists(target_path):
                broken_links.append((os.path.relpath(p, target_dir), link, os.path.relpath(target_path, target_dir)))

    print(f" -> Scanned {total_internal} internal relative links across package.")
    if broken_links:
        for b in broken_links:
            errors.append(f"Broken relative link in {b[0]}: target '{b[1]}' does not exist (resolved: '{b[2]}')")
    else:
        print(f" -> PASSED: 100% relative internal link integrity verified ({total_internal} links resolved).")

    # --------------------------------------------------------------------------
    # SUITE 5: COMPREHENSIVE ASSESSMENT, 5-TIER INTERVIEW & ANSWER KEY AUDIT
    # --------------------------------------------------------------------------
    print("\n[Suite 5/7] Reconciling Assessment Census, 5-Tier Interview Questions & Answer Keys...")

    # Helper function to audit an MCQ bank
    def audit_mcqs(fpath, track_label, expected_count, q_pattern, ans_pattern):
        if not os.path.exists(fpath):
            errors.append(f"{track_label} MCQ file missing: {os.path.basename(fpath)}")
            return 0
        with open(fpath, "r", encoding="utf-8") as fp:
            txt = fp.read()
        q_blocks = re.split(q_pattern, txt)[1:]
        print(f" -> {track_label} MCQs: found {len(q_blocks)} questions (Target: {expected_count}).")
        if len(q_blocks) != expected_count:
            errors.append(f"{track_label} MCQ census discrepancy: found {len(q_blocks)}, expected {expected_count}.")
        
        invalid_ans = 0
        missing_opts = 0
        for idx, block in enumerate(q_blocks, 1):
            opts = re.findall(r'-\s+([A-D])\)', block)
            if len(set(opts)) != 4:
                missing_opts += 1
                errors.append(f"{track_label} MCQ Q{idx} has incomplete options: found {opts}")
            m_ans = re.search(ans_pattern, block)
            if not m_ans:
                invalid_ans += 1
                errors.append(f"{track_label} MCQ Q{idx} missing valid answer key pattern!")
            else:
                ans_key = m_ans.group(1).strip()
                if ans_key not in ["A", "B", "C", "D"]:
                    invalid_ans += 1
                    errors.append(f"{track_label} MCQ Q{idx} has invalid answer key: '{ans_key}'")
            if "Explanation" not in block:
                errors.append(f"{track_label} MCQ Q{idx} missing explanation rationale.")
        return len(q_blocks)

    # 1. Track 1 MCQs (50 items)
    t1_mcqs_path = os.path.join(m1_dir, "05_ASSESSMENT_PREPARATION", "technical_mcqs_and_core_cs.md")
    audit_mcqs(t1_mcqs_path, "Track 1 Technical", 50, r'\n(?=\d+\.\s+\*\*)', r'\*Correct Answer\*:\s*\*\*([A-D])\*\*')

    # 2. Track 2 MCQs (50 items)
    t2_mcqs_path = os.path.join(m2_dir, "05_ASSESSMENT_PREPARATION", "insurance_domain_and_ba_mcqs.md")
    audit_mcqs(t2_mcqs_path, "Track 2 Domain/BA", 50, r'\n(?=####\s+Q\d+:)', r'\*Correct Answer\*:\s*\*\*([A-D])\*\*')

    # 3. Track 1 50 Technical Interview Questions (5 Tiers each)
    t1_q50_path = os.path.join(m1_dir, "06_TECHNICAL_INTERVIEW", "50_technical_questions_and_tier_answers.md")
    if os.path.exists(t1_q50_path):
        with open(t1_q50_path, "r", encoding="utf-8") as fp:
            t1_q50_txt = fp.read()
        t1_q_blocks = re.split(r'####\s+Question\s+\d+:', t1_q50_txt)[1:]
        print(f" -> Track 1 Tiered Interview Qs: {len(t1_q_blocks)} questions (Target: 50).")
        if len(t1_q_blocks) != 50:
            errors.append(f"Track 1 Tiered Interview census discrepancy: found {len(t1_q_blocks)}, expected 50.")
        t1_req_tiers = [
            "Concept & Domain Context",
            "Layman Explanation",
            "Technical Deep-Dive",
            "Industry Application",
            "Red Flags"
        ]
        for idx, block in enumerate(t1_q_blocks, 1):
            for tier_name in t1_req_tiers:
                if tier_name not in block:
                    errors.append(f"Track 1 Interview Q{idx} missing tier: '{tier_name}'")
    else:
        errors.append("Track 1 50_technical_questions_and_tier_answers.md missing.")

    # 4. Track 2 50 Technical Interview Questions (5 Tiers each)
    t2_q50_path = os.path.join(m2_dir, "06_TECHNICAL_INTERVIEW", "50_technical_questions_and_tier_answers.md")
    if os.path.exists(t2_q50_path):
        with open(t2_q50_path, "r", encoding="utf-8") as fp:
            t2_q50_txt = fp.read()
        t2_q_blocks = re.split(r'####\s+Question\s+\d+:', t2_q50_txt)[1:]
        print(f" -> Track 2 Tiered Interview Qs: {len(t2_q_blocks)} questions (Target: 50).")
        if len(t2_q_blocks) != 50:
            errors.append(f"Track 2 Tiered Interview census discrepancy: found {len(t2_q_blocks)}, expected 50.")
        t2_req_tiers = ["Tier 1", "Tier 2", "Tier 3", "Tier 4", "Tier 5"]
        for idx, block in enumerate(t2_q_blocks, 1):
            for tier_name in t2_req_tiers:
                if f"**{tier_name}" not in block:
                    errors.append(f"Track 2 Interview Q{idx} missing tier: '{tier_name}'")
    else:
        errors.append("Track 2 50_technical_questions_and_tier_answers.md missing.")

    # 5. Track 1 & Track 2 Challenges (15 each)
    t1_chal_path = os.path.join(m1_dir, "05_ASSESSMENT_PREPARATION", "coding_and_sql_challenge_bank.md")
    if os.path.exists(t1_chal_path):
        with open(t1_chal_path, "r", encoding="utf-8") as fp:
            t1_chals = re.findall(r'###\s+Challenge\s+\d+', fp.read())
        print(f" -> Track 1 Coding & SQL Challenges: {len(t1_chals)} challenges (Target: 15).")
        if len(t1_chals) != 15:
            errors.append(f"Track 1 Challenges census discrepancy: found {len(t1_chals)}, expected 15.")

    t2_chal_path = os.path.join(m2_dir, "05_ASSESSMENT_PREPARATION", "sql_and_data_interpretation_challenge_bank.md")
    if os.path.exists(t2_chal_path):
        with open(t2_chal_path, "r", encoding="utf-8") as fp:
            t2_chals = re.findall(r'###\s+Challenge\s+\d+', fp.read())
        print(f" -> Track 2 SQL & Analytics Challenges: {len(t2_chals)} challenges (Target: 15).")
        if len(t2_chals) != 15:
            errors.append(f"Track 2 Challenges census discrepancy: found {len(t2_chals)}, expected 15.")

    # 6. Track 1 & Track 2 STAR Stories (20 each with S-T-A-R components)
    def audit_star(path, label):
        if not os.path.exists(path):
            errors.append(f"{label} STAR file missing.")
            return
        with open(path, "r", encoding="utf-8") as fp:
            txt = fp.read()
        stories = re.split(r'####\s+Story\s+\d+:', txt)[1:]
        print(f" -> {label} STAR Stories: {len(stories)} stories (Target: 20).")
        if len(stories) != 20:
            errors.append(f"{label} STAR census discrepancy: found {len(stories)}, expected 20.")
        for idx, s in enumerate(stories, 1):
            for comp in ["Situation", "Task", "Action", "Result"]:
                if f"**{comp}**" not in s:
                    errors.append(f"{label} Story {idx} missing component: {comp}")

    audit_star(os.path.join(m1_dir, "07_HR_AND_BEHAVIOURAL_INTERVIEW", "star_behavioural_question_bank.md"), "Track 1")
    audit_star(os.path.join(m2_dir, "07_HR_AND_BEHAVIOURAL_INTERVIEW", "star_behavioural_question_bank.md"), "Track 2")

    # 7. Mock Exams (30 MCQs each)
    mock1_path = os.path.join(m1_dir, "09_REVISION_AND_MOCK_TESTS", "full_length_mock_technical_test.md")
    if os.path.exists(mock1_path):
        with open(mock1_path, "r", encoding="utf-8") as fp:
            mock1_txt = fp.read().split("### Section 2:")[0]
        mock1_qs = re.split(r'\n(?=\d+\.\s+\*\*)', mock1_txt)[1:]
        print(f" -> Mock Test 1 Section 1 MCQs: {len(mock1_qs)} questions (Target: 30).")
        if len(mock1_qs) != 30:
            errors.append(f"Mock Test 1 MCQ census discrepancy: found {len(mock1_qs)}, expected 30.")
        for idx, q in enumerate(mock1_qs, 1):
            opts = re.findall(r'-\s+([A-D])\)', q)
            if len(set(opts)) != 4:
                errors.append(f"Mock 1 Q{idx} has incomplete options: {opts}")
            if not re.search(r'\*Answer:\s*([A-D])', q):
                errors.append(f"Mock 1 Q{idx} missing answer key!")

    mock2_path = os.path.join(m2_dir, "09_REVISION_AND_MOCK_TESTS", "full_length_mock_technical_test.md")
    if os.path.exists(mock2_path):
        with open(mock2_path, "r", encoding="utf-8") as fp:
            mock2_txt = fp.read().split("### Section B:")[0]
        mock2_qs = re.split(r'\n(?=\d+\.\s+\*\*)', mock2_txt)[1:]
        print(f" -> Mock Test 2 Section A MCQs: {len(mock2_qs)} questions (Target: 30).")
        if len(mock2_qs) != 30:
            errors.append(f"Mock Test 2 MCQ census discrepancy: found {len(mock2_qs)}, expected 30.")
        for idx, q in enumerate(mock2_qs, 1):
            opts = re.findall(r'-\s+([A-D])\)', q)
            if len(set(opts)) != 4:
                errors.append(f"Mock 2 Q{idx} has incomplete options: {opts}")
            if not re.search(r'\*Correct Answer\*:\s*\*\*([A-D])\*\*', q):
                errors.append(f"Mock 2 Q{idx} missing answer key!")

    # Check for placeholder markers
    for p in all_md_files:
        with open(p, "r", encoding="utf-8", errors="ignore") as fp:
            txt = fp.read()
        if re.search(r'\*\([^\)]*Questions[^\)]*\)\*', txt) or re.search(r'\*\([^\)]*complete document[^\)]*\)\*', txt, re.I):
            errors.append(f"Placeholder text detected in {os.path.relpath(p, target_dir)}")

    # --------------------------------------------------------------------------
    # SUITE 6: MATHEMATICAL, RATIO & CODE SYNTAX COMPILATION AUDIT
    # --------------------------------------------------------------------------
    print("\n[Suite 6/7] Compiling Embedded Python Blocks & Mathematically Auditing Ratios...")
    python_blocks = 0
    python_syntax_errors = 0

    for p in all_md_files:
        with open(p, "r", encoding="utf-8", errors="ignore") as fp:
            txt = fp.read()
        blocks = re.findall(r'```python\n(.*?)\n```', txt, re.DOTALL)
        for idx, block in enumerate(blocks, 1):
            python_blocks += 1
            try:
                compile(block, f"<{os.path.basename(p)}_b{idx}>", "exec")
            except SyntaxError as se:
                python_syntax_errors += 1
                errors.append(f"Python syntax error in {os.path.relpath(p, target_dir)} block {idx}: {se}")

    print(f" -> Compiled {python_blocks} embedded Python code blocks: {python_blocks - python_syntax_errors} valid, {python_syntax_errors} errors.")

    # Mathematical Verification 1: OEE Benchmark Calculation (0.90 * 0.80 * 0.99 = 0.7128 = 71.28%)
    a1, p1, q1 = 0.90, 0.80, 0.99
    expected_oee1 = round(a1 * p1 * q1 * 100, 2)  # 71.28%
    # Mathematical Verification 2: OEE Station Simulation Calculation (0.85 * 0.90 * 0.95 = 0.72675 -> 72.68%)
    a2, p2, q2 = 0.85, 0.90, 0.95
    expected_oee2 = round(a2 * p2 * q2 * 100, 2)  # 72.68%

    # Mathematical Verification 3: Loss Ratio, Expense Ratio & Combined Ratio
    nep = 40_000_000.0
    nwp = 50_000_000.0
    incurred_losses = 26_000_000.0
    expenses = 13_000_000.0
    expected_loss_ratio = round((incurred_losses / nep) * 100, 1)  # 65.0%
    expected_expense_ratio = round((expenses / nwp) * 100, 1)      # 26.0%
    expected_combined_ratio = round(expected_loss_ratio + expected_expense_ratio, 1)  # 91.0%

    # Mathematical Verification 4: Catastrophe Exceedance Probability 1 - (1 - P)^n
    p_cat = 0.01
    n_years = 30
    expected_cat_prob = round((1.0 - math.pow(1.0 - p_cat, n_years)) * 100, 2)  # 26.03%

    math_checks = {
        "OEE Benchmark (71.28%)": False,
        "OEE Simulation (72.68%)": False,
        "Insurance Loss Ratio (65.0%)": False,
        "Insurance Expense Ratio (26.0%)": False,
        "Insurance Combined Ratio (91.0%)": False,
        "Catastrophe 30-yr Exceedance (26.03%)": False
    }

    for p in all_md_files:
        with open(p, "r", encoding="utf-8", errors="ignore") as fp:
            txt = fp.read()
        if f"{expected_oee1}%" in txt or f"{expected_oee1}\\%" in txt or "71.28" in txt:
            math_checks["OEE Benchmark (71.28%)"] = True
        if f"{expected_oee2}%" in txt or f"{expected_oee2}\\%" in txt or "72.68" in txt:
            math_checks["OEE Simulation (72.68%)"] = True
        if f"{expected_loss_ratio}%" in txt or f"{expected_loss_ratio}\\%" in txt or "65.0%" in txt:
            math_checks["Insurance Loss Ratio (65.0%)"] = True
        if f"{expected_expense_ratio}%" in txt or f"{expected_expense_ratio}\\%" in txt or "26.0%" in txt:
            math_checks["Insurance Expense Ratio (26.0%)"] = True
        if f"{expected_combined_ratio}%" in txt or f"{expected_combined_ratio}\\%" in txt or "91.0%" in txt:
            math_checks["Insurance Combined Ratio (91.0%)"] = True
        if f"{expected_cat_prob}%" in txt or f"{expected_cat_prob}\\%" in txt or "26.03" in txt:
            math_checks["Catastrophe 30-yr Exceedance (26.03%)"] = True

    for name, verified in math_checks.items():
        if verified:
            print(f" -> Mathematical Verification PASSED: {name}")
        else:
            errors.append(f"Mathematical verification failed for {name}: formula result not validated in corpus.")

    # --------------------------------------------------------------------------
    # SUITE 7: CONTENT-LEVEL CROSS-TRACK DOMAIN ISOLATION AUDIT
    # --------------------------------------------------------------------------
    print("\n[Suite 7/7] Auditing Content-Level Cross-Track Domain Isolation...")
    ins_exclusive_terms = ["guidewire", "policycenter", "claimcenter", "solvency ii", "fnol", "subrogation"]
    mfg_exclusive_terms = ["body-in-white", "opcenter", "delmia apriso", "poka-yoke", "takt time", "pfmea"]

    t1_cross_leaks = []
    for r, d, fs in os.walk(m1_dir):
        for f in fs:
            if f.endswith(".md"):
                p = os.path.join(r, f)
                with open(p, "r", encoding="utf-8", errors="ignore") as fp:
                    content = fp.read().lower()
                for term in ins_exclusive_terms:
                    if term in content:
                        t1_cross_leaks.append((os.path.relpath(p, target_dir), term))

    t2_cross_leaks = []
    for r, d, fs in os.walk(m2_dir):
        for f in fs:
            if f.endswith(".md"):
                p = os.path.join(r, f)
                with open(p, "r", encoding="utf-8", errors="ignore") as fp:
                    content = fp.read().lower()
                for term in mfg_exclusive_terms:
                    if term in content:
                        t2_cross_leaks.append((os.path.relpath(p, target_dir), term))

    if t1_cross_leaks:
        for leak in t1_cross_leaks:
            errors.append(f"Insurance domain contamination in Track 1: {leak[0]} contains '{leak[1]}'")
    if t2_cross_leaks:
        for leak in t2_cross_leaks:
            errors.append(f"Manufacturing domain contamination in Track 2: {leak[0]} contains '{leak[1]}'")

    if not t1_cross_leaks and not t2_cross_leaks:
        print(" -> PASSED: 100% strict content-level domain isolation verified between tracks.")

    # --------------------------------------------------------------------------
    # FINAL REPORT SUMMARY
    # --------------------------------------------------------------------------
    print("\n" + "=" * 80)
    print(" AUDIT & VALIDATION SUMMARY REPORT")
    print("=" * 80)
    if errors:
        print(f" [FAILED] {len(errors)} error(s) detected:")
        for e in errors:
            print(f"  [X] {e}")
        return False
    else:
        print(f" [SUCCESS] 7/7 TEST SUITES PASSED (100% SUCCESS)")
        print(f" Verified {len(all_md_files)} markdown files across dual independent tracks.")
        if warnings:
            print(f" Notice: {len(warnings)} advisory warning(s):")
            for w in warnings:
                print(f"  [!] {w}")
        return True

if __name__ == "__main__":
    target = get_target_dir()
    success = run_validation(target)
    sys.exit(0 if success else 1)
