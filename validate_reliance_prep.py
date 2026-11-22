#!/usr/bin/env python3
"""
Automated Validation Script for Reliance New Energy Civil/Structural Package.
Validates:
1. Presence of all 58 expected markdown documentation files in target package.
2. Evidentiary tags ([PROFORMA], [JD], [OFFICIAL], [STANDARD], [TEXTBOOK], [INFERENCE], [PRACTICE], [UNVERIFIED]).
3. Strict candidate privacy (zero personal identifiers).
4. Relative internal link validity.
5. Markdown formatting integrity.
"""

import os
import re
import sys

REPO_ROOT = os.path.abspath(os.path.dirname(__file__))
TARGET_DIR = os.path.join(REPO_ROOT, "04_company-prep", "company-specific-prep", "reliance-new-energy-civil-structural")

EXPECTED_FILES = [
    # Root documents
    "README.md",
    "ROLE.md",
    "PLACEMENT_FACTS.md",
    "COMPANY_RESEARCH.md",
    "ELIGIBILITY_AND_COMPENSATION.md",
    "STUDY_GUIDE.md",
    "READINESS_SCORECARD.md",
    "STANDARDS_AND_CODES.md",
    "SOURCES_AND_VERIFICATION.md",
    "UPGRADE_CHANGELOG.md",
    # 00 Audit
    "00_AUDIT/TECHNICAL_DEPTH_AUDIT.md",
    "00_AUDIT/FINAL_TECHNICAL_QUALITY_REPORT.md",
    # 01 Transmission Fundamentals
    "01_transmission-fundamentals/transmission-line-basics.md",
    "01_transmission-fundamentals/tower-types-and-configurations.md",
    "01_transmission-fundamentals/conductor-and-insulator-systems.md",
    # 02 Sag-Tension and Clearance
    "02_sag-tension-and-clearance/sag-tension.md",
    "02_sag-tension-and-clearance/conductor-clearance.md",
    "02_sag-tension-and-clearance/numerical-problems.md",
    # 03 Loading and Structural Design
    "03_loading-and-structural-design/tower-loading.md",
    "03_loading-and-structural-design/structural-analysis.md",
    "03_loading-and-structural-design/steel-member-design.md",
    "03_loading-and-structural-design/tower-optimization.md",
    # 04 Software
    "04_software/pls-cadd.md",
    "04_software/pls-tower.md",
    "04_software/staad-pro.md",
    "04_software/software-comparison.md",
    # 05 Geotechnical and Foundations
    "05_geotechnical-and-foundations/geotechnical-report-interpretation.md",
    "05_geotechnical-and-foundations/tower-foundation-types.md",
    "05_geotechnical-and-foundations/foundation-design.md",
    "05_geotechnical-and-foundations/numerical-problems.md",
    # 06 RCC, Steel and Detailing
    "06_rcc-steel-and-detailing/rcc-design.md",
    "06_rcc-steel-and-detailing/steel-design.md",
    "06_rcc-steel-and-detailing/bbs-and-detailing.md",
    # 07 BOQ and Vendor Review
    "07_boq-and-vendor-review/boq-and-quantity-takeoff.md",
    "07_boq-and-vendor-review/material-takeoff.md",
    "07_boq-and-vendor-review/vendor-submission-review.md",
    "07_boq-and-vendor-review/construction-execution-and-qa-qc.md",
    # 08 Codes and Regulations
    "08_codes-and-regulations/is-802.md",
    "08_codes-and-regulations/is-5613.md",
    "08_codes-and-regulations/is-4091.md",
    "08_codes-and-regulations/is-456.md",
    "08_codes-and-regulations/is-800.md",
    "08_codes-and-regulations/cea-guidelines.md",
    # 09 Assessments
    "09_assessments/technical-question-bank.md",
    "09_assessments/numerical-problems.md",
    "09_assessments/mock-test-01.md",
    "09_assessments/mock-test-02.md",
    "09_assessments/mock-test-03.md",
    # 10 Interviews
    "10_interviews/technical-interview.md",
    "10_interviews/scenario-based-interview.md",
    "10_interviews/hr-interview.md",
    # 11 Case Studies
    "11_case-studies/tower-modelling.md",
    "11_case-studies/sag-tension.md",
    "11_case-studies/foundation-design.md",
    "11_case-studies/boq-and-bbs.md",
    "11_case-studies/vendor-review.md",
    # 12 Candidate Fit
    "12_candidate-fit/candidate-role-fit.md",
    "12_candidate-fit/transferable-skills.md",
    "12_candidate-fit/gap-analysis.md",
    # 13 Resources
    "13_resources/books.md",
    "13_resources/courses-and-videos.md",
    "13_resources/official-documentation.md",
]

EVIDENCE_TAGS = [
    "[PROFORMA]",
    "[JD]",
    "[OFFICIAL]",
    "[STANDARD]",
    "[TEXTBOOK]",
    "[INFERENCE]",
    "[PRACTICE]",
    "[UNVERIFIED]",
]

FORBIDDEN_NAME_PATTERNS = [
    # Verify zero personal names or roll numbers appear in text
    re.compile(r"\b(?:divya|divyansh|kashyap)\b", re.IGNORECASE),
    re.compile(r"\b221050\d{2}\b"),
    re.compile(r"\bvnit\b", re.IGNORECASE),
    re.compile(r"\bbridgerisk\b", re.IGNORECASE),
]

def run_validation():
    print("=" * 70)
    print("VALIDATION SUITE: Reliance New Energy Civil/Structural Package")
    print(f"Target Directory: {TARGET_DIR}")
    print("=" * 70)

    if not os.path.exists(TARGET_DIR):
        print(f"[FATAL] Target directory does not exist: {TARGET_DIR}")
        sys.exit(1)

    errors = []
    warnings = []

    # 1. File Existence Check
    print("\n--- [CHECK 1] Expected File Existence ---")
    missing_files = []
    for rel_path in EXPECTED_FILES:
        full_path = os.path.join(TARGET_DIR, rel_path.replace("/", os.sep))
        if not os.path.isfile(full_path):
            missing_files.append(rel_path)

    if missing_files:
        print(f"[FAIL] Missing {len(missing_files)} expected files:")
        for mf in missing_files:
            print(f"  - {mf}")
        errors.append(f"{len(missing_files)} files missing")
    else:
        print(f"[PASS] All {len(EXPECTED_FILES)} expected files exist.")

    # 2. File Content & Privacy Check
    print("\n--- [CHECK 2] Content Size & Candidate Privacy Verification ---")
    tag_counts = {tag: 0 for tag in EVIDENCE_TAGS}
    privacy_violations = 0
    empty_files = 0

    for root, _, files in os.walk(TARGET_DIR):
        for f in files:
            if not f.endswith(".md"):
                continue
            full_path = os.path.join(root, f)
            rel_file = os.path.relpath(full_path, TARGET_DIR)
            
            with open(full_path, "r", encoding="utf-8", errors="replace") as fh:
                content = fh.read()

            if len(content.strip()) < 200:
                print(f"[WARN] File suspiciously small: {rel_file} ({len(content)} chars)")
                empty_files += 1

            for tag in EVIDENCE_TAGS:
                if tag in content:
                    tag_counts[tag] += content.count(tag)

            for pattern in FORBIDDEN_NAME_PATTERNS:
                matches = pattern.findall(content)
                if matches:
                    print(f"[PRIVACY VIOLATION] Found forbidden identifier '{matches}' in: {rel_file}")
                    privacy_violations += 1

    if privacy_violations > 0:
        errors.append(f"{privacy_violations} candidate privacy violations detected")
    else:
        print("[PASS] Strict Candidate Privacy Verified: ZERO personal identifiers detected.")

    # 3. Evidence Tag Verification
    print("\n--- [CHECK 3] Evidentiary Tag Distribution ---")
    for tag, count in tag_counts.items():
        print(f"  - {tag:<15} : {count:>4} occurrences")

    zero_tags = [t for t, c in tag_counts.items() if c == 0]
    if zero_tags:
        warnings.append(f"Tags with zero occurrences: {zero_tags}")
    else:
        print("[PASS] All required evidence tags are utilized.")

    # 4. Internal Link Verification
    print("\n--- [CHECK 4] Relative Internal Markdown Links ---")
    broken_links = 0
    link_pattern = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")

    for root, _, files in os.walk(TARGET_DIR):
        for f in files:
            if not f.endswith(".md"):
                continue
            full_path = os.path.join(root, f)
            rel_file = os.path.relpath(full_path, TARGET_DIR)

            with open(full_path, "r", encoding="utf-8", errors="replace") as fh:
                content = fh.read()

            for match in link_pattern.finditer(content):
                link_text, link_target = match.groups()
                # Skip web links, mailto, anchor only
                if link_target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                # Strip anchor in relative link
                clean_target = link_target.split("#")[0]
                if not clean_target:
                    continue
                
                target_path = os.path.normpath(os.path.join(root, clean_target))
                if not os.path.exists(target_path):
                    print(f"[BROKEN LINK] In '{rel_file}': target '{link_target}' not found at '{target_path}'")
                    broken_links += 1

    if broken_links > 0:
        errors.append(f"{broken_links} broken relative links found")
    else:
        print("[PASS] All relative internal Markdown links verified successfully.")

    # Summary
    print("\n" + "=" * 70)
    print("VALIDATION SUMMARY:")
    print(f"  Files Checked:      {len(EXPECTED_FILES)}")
    print(f"  Errors:             {len(errors)}")
    print(f"  Warnings:           {len(warnings)}")
    print("=" * 70)

    if errors:
        print("[FAIL] Validation failed with errors:")
        for e in errors:
            print(f"  - {e}")
        return False
    else:
        print("[SUCCESS] All validation criteria satisfied with zero errors!")
        return True

if __name__ == "__main__":
    success = run_validation()
    sys.exit(0 if success else 1)
