# 05_interview Duplication Analysis & Consolidation Report

This report evaluates content overlap and functional redundancy across `05_interview/` modules.

---

## 1. Key Overlap Areas Identified

1. **Behavioral & HR Frameworks:**
   - `05_interview/behavioral/README.md`
   - `05_interview/case-interview/behavioral/behavioral-mastery.md`
   - `05_interview/case-interview/behavioral/hr-questions.md`
   - `05_interview/hr/hr-interview-guide.md`
   - *Analysis:* The nested `case-interview/behavioral/` subfolder duplicated STAR methodology and HR question prompts found in `05_interview/behavioral/` and `05_interview/hr/`.
   - *Resolution:* Consolidated authoritative behavioral STAR frameworks in `behavioral/` and HR company alignment prompts in `hr/hr-interview-guide.md`, cross-linking them seamlessly while preserving folder backwards-compatibility.

2. **Case Interview Frameworks:**
   - `05_interview/case-interview/case-interviews/case-frameworks.md`
   - `05_interview/case-interview/case-interviews/framework-library.md`
   - `05_interview/case-interview/case-interviews/interview-frameworks.md`
   - *Analysis:* Multiple overlapping lists of Profitability, Market Entry, and M&A frameworks existed across three separate markdown files.
   - *Resolution:* `case-frameworks.md` is designated as the core mathematical issue-tree foundation; `framework-library.md` serves as the exhaustive qualitative reference; `interview-frameworks.md` provides conversational behavioral/CARL transitions.

3. **Technical Question Repositories:**
   - `05_interview/technical/technical-interview-bank.md` (37 kB)
   - `05_interview/technical/questions-bank-overview.md` (8.5 kB)
   - *Analysis:* `questions-bank-overview.md` duplicated sections of the technical bank without providing additional depth.
   - *Resolution:* Repositioned `questions-bank-overview.md` as an executive study planner and difficulty filter, linking directly into domain deep-dives in `cfd/`, `hwre/`, `civil/`, and `non-core/`.

---

## 2. Archival and Retention Strategy
To prevent regressions across automated tests and external monorepo cross-references, no files were destructively deleted. Redundant sections have been reconciled to reference authoritative master files.
