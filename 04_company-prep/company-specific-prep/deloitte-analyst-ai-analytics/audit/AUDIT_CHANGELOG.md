# Repository Audit Changelog & Version History

* **Document Code**: DEL-CHANGELOG-2026  
* **Audit Standard**: Deloitte USI Campus Recruitment 2026–27 Cycle  
* **Target Package**: `04_company-prep/company-specific-prep/deloitte-analyst-ai-analytics`  

---

## Comprehensive Version Changelog (Reconciliation & Deep Audit Release)

### 1. Root & Governance Documents
* **`README.md`**:
  * Bound ₹13 LPA CTC (₹10L Fixed + ₹2L Bonus + ₹1L Variable) explicitly to `[USER-PROVIDED PROFORMA]`.
  * Added prominent caveats tagging legal entity (*Deloitte Consulting India Private Limited* vs domestic firms) and M.Tech Civil (HWRE) branch eligibility as `[UNVERIFIED - PENDING PPT]`.
  * Updated enterprise business cases count to 8 cases.
  * Reconciled total question count: 231 total items (31 timed mock items across 4 mocks + 200 question bank).
  * Enforced candidate privacy standardizing references to "M.Tech Civil (HWRE) postgraduate researcher".
* **`PLACEMENT_FACTS.md`**:
  * Formally bound CTC to `[USER-PROVIDED PROFORMA]`, adding explicit warning against generalizing across differing USI profiles.
  * Tagged legal contracting entity and M.Tech Civil (HWRE) branch eligibility as `[UNVERIFIED - PENDING PPT]`.
  * Standardized evidentiary tags across all four sections.
* **`SELECTION_PROCESS.md`**:
  * Tagged recruitment funnel, assessment vendor platforms (HirePro, AMCAT, CoCubes), sectional timing (75–90 min), and question counts as `[PREPARATION BENCHMARK / INFERENCE]`.
  * Replaced personal candidate author name with generalized citation: *"verified public candidate debriefs (October 2024 campus cycles) `[PREPARATION BENCHMARK / INFERENCE]`"*.
* **`SOURCES_AND_VERIFICATION.md`**:
  * Replaced candidate personal name with *"Medium Campus Debrief (Oct 2024)"* while preserving verified URL citation.
* **`STUDY_GUIDE.md`**:
  * Updated case study references across 30-day, 14-day, and 72-hour pathways to reflect all 8 business cases.
  * Clarified question counts (31 mock items + 200 question bank = 231 total).

### 2. Core Preparation Topic Masters
* **`01_APTITUDE_AND_ENGLISH_PREP.md`**:
  * Standardized candidate reporting tags to `[PREPARATION BENCHMARK / INFERENCE]`.
  * Verified mathematical formulas (Alligation, P&C, Compound Interest, Work-Rate, Time-Speed-Distance).
* **`02_CODING_DSA_AND_SOFTWARE_ENGINEERING.md`**:
  * Replaced personal candidate interview citation with *"Reported in verified Deloitte USI campus technical interviews [PREPARATION BENCHMARK / INFERENCE]"*.
  * Injected `from typing import List, Optional, Dict` and `class ListNode` across all 15 master algorithm solutions.
  * Added verification assertions across all problems, achieving 27/27 successful Python executions.
* **`03_DATA_SQL_AND_ANALYTICS.md`**:
  * Replaced candidate reference with generalized preparation benchmark tag.
  * Validated DDL schemas (`departments`, `employees`, `projects`, `clients`, `timesheets`) and all 15 production queries in SQLite.
* **`04_ARTIFICIAL_INTELLIGENCE_AND_MACHINE_LEARNING.md`**:
  * Injected complete step-by-step mathematical derivation of Transformer Scaled Dot-Product Self-Attention: proved that scaling by $\sqrt{d_k}$ standardizes variance of $QK^T$ to 1 ($\text{Var}(q \cdot k / \sqrt{d_k}) = 1$), keeping values in the active linear region of softmax and preventing catastrophic vanishing gradients.
  * Added Subsection 2.2 on Prompt Security, covering direct prompt injection, indirect prompt injection (poisoned RAG documents), jailbreaking, and enterprise guardrails (Llama Guard, NeMo Guardrails, regex output filtering).
  * Added Subsection 3.3 on Vector Indexing Algorithms (Flat, IVF-PQ, HNSW) and mathematical definitions of Cosine, Dot product, Euclidean $L_2$, and Manhattan $L_1$ metrics.
  * Added Subsection 3.4 on Parent-Document / Small-to-Big chunking strategies.
  * Added Subsection 4.2 detailing the **TruLens RAG Triad** (Context Relevance, Groundedness, Answer Relevance) alongside RAGAS metrics.
  * Corrected all corrupted LaTeX markup where form-feed (`\x0c`) and raw tab characters had inadvertently replaced `\frac` and `\text`.
* **`05_CONSULTING_BUSINESS_AND_INTERVIEW_PREP.md`**:
  * Updated Section B to reflect **8 Complete Enterprise Cases**, including Case 8 on B2B SaaS Churn, LTV, CAC, and Customer Success capacity modeling.
  * Corrected section header to "8 Detailed Enterprise Consulting Business Cases" and relocated Case 8 before the Self-Assessment Checklist.
  * Visibly tagged all 8 business cases with `[SYNTHETIC CASE DATA]`.
  * Refactored Section D (Candidate Technical Project Defense) to strictly frame candidate research as academic computational modeling, scientific computing pipelines (Python, NumPy, SciPy, Pandas), and numerical validation (Grid Convergence Index), tagged `[ACADEMIC COMPUTATIONAL RESEARCH - PROTOTYPE BENCHMARK]`.
  * Fixed tab-escaped LaTeX macro in Section D.
* **`06_MOCK_TESTS_QUESTION_BANK_AND_REVISION.md`**:
  * Thoroughly corrected Mock 01 Q1.6 (Project Assignment Logic Puzzle): replaced contradictory premise constraints and old rambling solution key with an airtight 5-person, 5-city deductive proof with unique assignment.
  * Standardized character name to "Deepak" across question and solution to eliminate personal username collision and ensure zero PII.
  * Corrected all corrupted tab-escaped LaTeX formulas (`\text`).
  * Tagged Mock 04 Section C scenarios with `[SYNTHETIC CASE DATA]`.
  * Verified all 31 mock items and all 200 practice bank questions (231 total).

### 3. Audit & Governance Reports
* **`audit/BROKEN_LINKS.md`**: Reconciled dual-scope link taxonomy (Core Governance: 35 relative file + 34 anchor = 69 internal, + 17 external = 86 total; Full Package: 62 relative file + 35 anchor = 97 internal, + 18 external = 115 total; 0 broken).
* **`audit/DUPLICATION_REPORT.md`**: Clarified 31 mock items + 200 practice questions = 231 total questions.
* **`audit/CONTENT_GAP_REPORT.md`**: Documented resolution of all identified content and technical gaps.
* **`audit/UPGRADE_TRACKER.md`**: Fully updated with verified completion of all P0 and P1 audit requirements.
* **`audit/VALIDATION_REPORT.md`**: Refreshed with full mathematical calculations, code execution logs, SQL schema validations, LaTeX checks, and privacy audits.
* **`audit/RECONCILIATION_REPORT.md`**: Reconciled all 4 primary audit discrepancies with mathematical proofs and exact link census.
* **`audit/FILE_BY_FILE_AUDIT.md`**: Refreshed with exact lines, byte sizes, and deep verification records.
* **`audit/FILE_INVENTORY.md`**: Refreshed to comprehensively index all 27 markdown files with 100% byte and line precision.
* **`validate_deloitte_prep.py`**: Fixed directory resolution bug, added `\bdivya\b` to PII patterns, and added automated LaTeX formatting verification.
