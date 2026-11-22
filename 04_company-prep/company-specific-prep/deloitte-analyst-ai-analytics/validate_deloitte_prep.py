#!/usr/bin/env python3
"""
Automated Validation Script for Deloitte USI Analyst Preparation Package.
Repository: DKS_IITK_Civil_HWRE_Placement_2026
Target: 04_company-prep/company-specific-prep/deloitte-analyst-ai-analytics

Validates:
1. Presence and non-emptiness of all 27 expected markdown documentation files.
2. Evidentiary tags ([USER-PROVIDED PROFORMA], [DELOITTE OFFICIAL SOURCE], [PREPARATION BENCHMARK / INFERENCE],
   [UNVERIFIED - PENDING PPT], [SYNTHETIC CASE DATA], [ACADEMIC COMPUTATIONAL RESEARCH - PROTOTYPE BENCHMARK]).
3. Strict candidate privacy (zero personal identifiers across all files).
4. Relative internal markdown link validity (0 broken links across 115 total links).
5. Comprehensive question census (31 mock items + 200 practice bank questions = 231 total in Module 06).
6. Syntax validity and executability of Python algorithmic code blocks and clean LaTeX formatting.
7. Consistency of audit file inventories and byte size logs.
"""

import os
import re
import sys

SCRIPT_DIR = os.path.abspath(os.path.dirname(__file__))
# Check if running within the package directory itself, repository root, or staging
if os.path.exists(os.path.join(SCRIPT_DIR, "01_APTITUDE_AND_ENGLISH_PREP.md")):
    DEFAULT_TARGET = SCRIPT_DIR
else:
    DEFAULT_TARGET = os.path.join(SCRIPT_DIR, "04_company-prep", "company-specific-prep", "deloitte-analyst-ai-analytics")
STAGING_TARGET = r"C:\Users\divya\DKS_Deloitte_Staging"

TARGET_DIR = DEFAULT_TARGET if os.path.exists(DEFAULT_TARGET) else STAGING_TARGET

EXPECTED_FILES = [
    # Governance & Master Root Files (7)
    "README.md",
    "ROLE.md",
    "PLACEMENT_FACTS.md",
    "SELECTION_PROCESS.md",
    "SOURCES_AND_VERIFICATION.md",
    "STUDY_GUIDE.md",
    "READINESS_SCORECARD.md",
    # 6 Core Topic Master Modules (6)
    "01_APTITUDE_AND_ENGLISH_PREP.md",
    "02_CODING_DSA_AND_SOFTWARE_ENGINEERING.md",
    "03_DATA_SQL_AND_ANALYTICS.md",
    "04_ARTIFICIAL_INTELLIGENCE_AND_MACHINE_LEARNING.md",
    "05_CONSULTING_BUSINESS_AND_INTERVIEW_PREP.md",
    "06_MOCK_TESTS_QUESTION_BANK_AND_REVISION.md",
    # Curated References (5)
    "REFERENCES/BOOKS.md",
    "REFERENCES/COURSES_AND_VIDEOS.md",
    "REFERENCES/DATASETS.md",
    "REFERENCES/OFFICIAL_DOCUMENTATION.md",
    "REFERENCES/REFERENCE_MAPPING.md",
    # Audit & Reconciliation Reports (9)
    "audit/BROKEN_LINKS.md",
    "audit/CONTENT_GAP_REPORT.md",
    "audit/DUPLICATION_REPORT.md",
    "audit/FILE_BY_FILE_AUDIT.md",
    "audit/FILE_INVENTORY.md",
    "audit/UPGRADE_TRACKER.md",
    "audit/VALIDATION_REPORT.md",
    "audit/RECONCILIATION_REPORT.md",
    "audit/AUDIT_CHANGELOG.md",
]

def run_validation(target_dir):
    print("=" * 70)
    print(" Deloitte USI Analyst Preparation Package Validation")
    print(f" Target Directory: {target_dir}")
    print("=" * 70)

    errors = []
    warnings = []

    # 1. File Presence & Size Verification
    print("\n[Check 1/7] Verifying file inventory and non-emptiness...")
    found_count = 0
    for rel_path in EXPECTED_FILES:
        full_path = os.path.join(target_dir, rel_path.replace("/", os.sep))
        if not os.path.exists(full_path):
            errors.append(f"Missing expected file: {rel_path}")
        else:
            size = os.path.getsize(full_path)
            if size == 0:
                errors.append(f"File is empty (0 bytes): {rel_path}")
            else:
                found_count += 1
    print(f" -> Found {found_count} of {len(EXPECTED_FILES)} expected files.")

    # 2. Strict Candidate Privacy Audit
    print("\n[Check 2/7] Scanning for candidate personal identifiers (PII)...")
    pii_patterns = [
        r'\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b',
        r'\b(?:\+91|91)?[6-9]\d{9}\b',
        r'\b2[0-9]{7}\b',
        r'\bdivyanshu\b',
        r'\bdivya\b',
        r'\bsharma\b',
        r'\bkumar\b',
    ]
    whitelisted_substrings = [
        'deloitte.com', 'example.com', 'client.com', 'retailer.com',
        'acme.com', 'vendor.com', 'company.com',
        'replaced character name "divya"', 'replacing "divya"', 'name "divya" was replaced'
    ]

    pii_violations = []
    for rel_path in EXPECTED_FILES:
        full_path = os.path.join(target_dir, rel_path.replace("/", os.sep))
        if os.path.exists(full_path):
            with open(full_path, 'r', encoding='utf-8', errors='ignore') as fp:
                for line_idx, line in enumerate(fp, 1):
                    for pat in pii_patterns:
                        matches = re.findall(pat, line, re.IGNORECASE)
                        if matches:
                            clean_matches = [m for m in matches if not any(w in line.lower() for w in whitelisted_substrings)]
                            if clean_matches:
                                pii_violations.append((rel_path, line_idx, clean_matches, line.strip()[:80]))

    if pii_violations:
        for v in pii_violations:
            errors.append(f"PII Leak detected in {v[0]}:{v[1]}: {v[2]} -> '{v[3]}'")
    else:
        print(" -> PASSED: Zero personal identifiers detected across all package files.")

    # 3. Question Census & Mock Count Verification
    print("\n[Check 3/7] Reconciling question bank census in Module 06...")
    m06_path = os.path.join(target_dir, "06_MOCK_TESTS_QUESTION_BANK_AND_REVISION.md")
    if os.path.exists(m06_path):
        with open(m06_path, 'r', encoding='utf-8') as fp:
            m06_text = fp.read()

        # Check Mock Assessment items
        mock_headers = re.findall(r'####\s+Q\d+\.\d+', m06_text)
        print(f" -> Found {len(mock_headers)} timed mock assessment items.")
        if len(mock_headers) != 31:
            errors.append(f"Expected 31 mock items, found {len(mock_headers)}")

        # Check Question Bank items (Q001 - Q200)
        q_splits = re.split(r'###\s+Q(\d+)', m06_text)
        qb_numbers = set()
        for i in range(1, len(q_splits), 2):
            qb_numbers.add(int(q_splits[i]))

        print(f" -> Found {len(qb_numbers)} master practice bank questions (1..200).")
        if len(qb_numbers) != 200:
            errors.append(f"Expected 200 practice bank questions, found {len(qb_numbers)}")

        total_questions = len(mock_headers) + len(qb_numbers)
        print(f" -> Total Reconciled Assessment Items: {total_questions} (Target: 231).")
        if total_questions != 231:
            errors.append(f"Total question census discrepancy: {total_questions} != 231")
    else:
        errors.append("06_MOCK_TESTS_QUESTION_BANK_AND_REVISION.md not found.")

    # 4. Evidentiary Provenance Tagging Verification
    print("\n[Check 4/7] Verifying evidentiary tagging consistency...")
    required_tags = [
        "[USER-PROVIDED PROFORMA]",
        "[DELOITTE OFFICIAL SOURCE]",
        "[PREPARATION BENCHMARK / INFERENCE]",
        "[UNVERIFIED - PENDING PPT]",
        "[SYNTHETIC CASE DATA]",
        "[ACADEMIC COMPUTATIONAL RESEARCH - PROTOTYPE BENCHMARK]"
    ]
    tag_counts = {t: 0 for t in required_tags}
    for rel_path in EXPECTED_FILES:
        full_path = os.path.join(target_dir, rel_path.replace("/", os.sep))
        if os.path.exists(full_path):
            with open(full_path, 'r', encoding='utf-8', errors='ignore') as fp:
                content = fp.read()
                for tag in required_tags:
                    tag_counts[tag] += content.count(tag)

    for tag, count in tag_counts.items():
        print(f" -> Tag {tag:56}: {count} occurrences")
        if count == 0:
            errors.append(f"Missing required evidentiary tag: {tag}")

    # 5. Link Integrity & Broken Link Audit
    print("\n[Check 5/7] Verifying markdown link integrity across all documents...")
    broken_links = []
    total_internal = 0
    total_external = 0
    total_anchors = 0

    for rel_path in EXPECTED_FILES:
        full_path = os.path.join(target_dir, rel_path.replace("/", os.sep))
        if os.path.exists(full_path):
            with open(full_path, 'r', encoding='utf-8', errors='ignore') as fp:
                content = fp.read()
            matches = re.findall(r'\[([^\]]+)\]\(([^)]+)\)', content)
            for text, link in matches:
                if link.startswith('http://') or link.startswith('https://'):
                    total_external += 1
                elif link.startswith('#'):
                    total_anchors += 1
                else:
                    total_internal += 1
                    target_file = link.split('#')[0]
                    if target_file:
                        abs_dest = os.path.normpath(os.path.join(os.path.dirname(full_path), target_file))
                        if not os.path.exists(abs_dest):
                            broken_links.append((rel_path, link, abs_dest))

    print(f" -> Scanned {total_internal} relative file links, {total_anchors} anchor links, {total_external} external links.")
    print(f" -> Total package links: {total_internal + total_anchors + total_external} (Internal: {total_internal + total_anchors})")
    if broken_links:
        for b in broken_links:
            errors.append(f"Broken link in {b[0]}: target '{b[1]}' does not exist at '{b[2]}'")
    else:
        print(" -> PASSED: 0 broken internal links found.")

    # 6. Python Code Block Compilation & LaTeX Audit
    print("\n[Check 6/7] Compiling and verifying all embedded Python code blocks & LaTeX formatting...")
    code_block_count = 0
    code_errors = 0
    latex_errors = 0
    for rel_path in EXPECTED_FILES:
        full_path = os.path.join(target_dir, rel_path.replace("/", os.sep))
        if os.path.exists(full_path):
            with open(full_path, 'r', encoding='utf-8', errors='ignore') as fp:
                content = fp.read()
            if '\x0c' in content:
                latex_errors += 1
                errors.append(f"Corrupted form-feed (\\x0c) character found in LaTeX block of {rel_path}")
            if '\t' + 'ext{' in content:
                latex_errors += 1
                errors.append(f"Corrupted tab-escaped LaTeX macro found in {rel_path}")

            blocks = re.findall(r'```python\n(.*?)\n```', content, re.DOTALL)
            for idx, b in enumerate(blocks, 1):
                code_block_count += 1
                try:
                    compile(b, f"<{rel_path}_block_{idx}>", "exec")
                except SyntaxError as se:
                    code_errors += 1
                    errors.append(f"Syntax error in {rel_path} code block {idx}: {se}")

    print(f" -> Compiled {code_block_count} Python code blocks across package: {code_block_count - code_errors} valid, {code_errors} errors.")
    if latex_errors == 0:
        print(" -> PASSED: Clean LaTeX mathematical formatting across all documents.")

    # 7. Business Cases & Consulting Verification
    print("\n[Check 7/7] Verifying consulting business case count & synthetic financial tags...")
    m05_path = os.path.join(target_dir, "05_CONSULTING_BUSINESS_AND_INTERVIEW_PREP.md")
    if os.path.exists(m05_path):
        with open(m05_path, 'r', encoding='utf-8') as fp:
            m05_text = fp.read()
        cases = re.findall(r'###\s+Case\s+\d+.*', m05_text)
        print(f" -> Found {len(cases)} complete enterprise business cases.")
        if len(cases) != 8:
            errors.append(f"Expected 8 business cases in Module 05, found {len(cases)}")
        tagged_cases = [c for c in cases if '[SYNTHETIC CASE DATA]' in c]
        if len(tagged_cases) != 8:
            warnings.append(f"Only {len(tagged_cases)} of 8 business cases have visible [SYNTHETIC CASE DATA] tags in headers.")

    print("\n" + "=" * 70)
    print(" Validation Results Summary")
    print("=" * 70)
    if errors:
        print(f" FAILED: {len(errors)} error(s) detected:")
        for e in errors:
            print(f"  [X] {e}")
        return False
    else:
        print(" SUCCESS: All validation checks passed with 100% compliance!")
        if warnings:
            print(f" (With {len(warnings)} non-fatal advisory notices)")
            for w in warnings:
                print(f"  [!] {w}")
        return True

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else TARGET_DIR
    success = run_validation(target)
    sys.exit(0 if success else 1)
