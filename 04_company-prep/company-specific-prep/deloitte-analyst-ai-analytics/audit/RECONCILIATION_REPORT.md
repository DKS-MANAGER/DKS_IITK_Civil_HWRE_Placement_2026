# Audit Discrepancy & Repository Reconciliation Report

* **Document Code**: DEL-AUDIT-RECON-2026
* **Target Package**: `04_company-prep/company-specific-prep/deloitte-analyst-ai-analytics`
* **Audit Standard**: Deloitte USI Campus Recruitment 2026–27 Cycle
* **Status**: Reconciled, Verified & Mathematically Audited

---

## Executive Summary of Audit Findings & Reconciliations

An independent technical audit of the Deloitte Analyst (AI, Analytics & Technology Consulting) preparation repository identified four core surface-level discrepancies between audit logs, the master README, and physical git tree artifacts. This document provides a transparent, question-by-question, byte-by-byte reconciliation.

---

## 1. Discrepancy 1: Question Bank vs. Mock Assessment Census

### The Surface Conflict
* The root `README.md` previously described *"200 solved practice questions and 4 full-length timed mock assessments"*.
* `audit/FILE_BY_FILE_AUDIT.md` reported *"231 questions"*.
* `audit/DUPLICATION_REPORT.md` described *"31 mock items plus 200 practice questions"*.
* A prior reviewer questioned whether there were 200, 231, or 235 questions.

### Reconciled Census & Architecture
The questions in `06_MOCK_TESTS_QUESTION_BANK_AND_REVISION.md` are divided into two distinct pedagogical tiers:
1. **Section A: 4 Full-Length Timed Mock Assessments**:
   * **Mock 01 (Diagnostic Baseline)**: 11 distinct items (Q1.1 to Q1.11) covering Quantitative Aptitude (Q1.1–Q1.4), Logical Reasoning & Verbal (Q1.5–Q1.7), and Technical Fundamentals (Q1.8–Q1.11).
   * **Mock 02 (Foundational Technical)**: 6 distinct items (Q2.1 to Q2.6) covering Algorithmic Python (Q2.1–Q2.2), SQL Window Functions (Q2.3–Q2.4), and Applied Statistics / A/B Testing (Q2.5–Q2.6).
   * **Mock 03 (Advanced AI, Data Engineering & Architecture)**: 6 distinct items (Q3.1 to Q3.6) covering PySpark Salting & Delta Lake (Q3.1–Q3.2), Machine Learning Regularization & Stationarity (Q3.3–Q3.4), and Enterprise RAG & Knowledge Graph Centrality (Q3.5–Q3.6).
   * **Mock 04 (Full-Spectrum Consulting Simulation)**: 8 distinct items (Q4.1 to Q4.8) covering Bayes' Theorem & CPM Networks (Q4.1–Q4.2), Python LRU Cache & SQL Purchase Order Variance (Q4.3–Q4.4), ERP 3-Way Match & Working Capital DSO (Q4.5–Q4.6), and MECE Cloud Issue Tree & Behavioral Defense (Q4.7–Q4.8).
   * **Total Mock Assessment Items**: $11 + 6 + 6 + 8 = \mathbf{31\text{ items}}$.
2. **Section B: Master Solved Practice Question Bank**:
   * Exactly 200 questions numbered sequentially from `Q001` to `Q200` across 10 distinct domains (20 questions per domain):
     * Section 1: Quantitative Aptitude (Q001–Q020)
     * Section 2: Logical Reasoning & Syllogisms (Q021–Q040)
     * Section 3: Verbal Ability & Business English (Q041–Q060)
     * Section 4: Python Programming & Algorithmic Problem Solving (Q061–Q080)
     * Section 5: SQL & Relational Database Queries (Q081–Q100)
     * Section 6: Statistics, Probability & A/B Testing (Q101–Q120)
     * Section 7: Data Engineering, Cloud & Lakehouse (Q121–Q140)
     * Section 8: Machine Learning, NLP & Time-Series (Q141–Q160)
     * Section 9: Generative AI, RAG & Agentic Workflows (Q161–Q180)
     * Section 10: Graph Analytics, ERP & Business Cases (Q181–Q200)
   * **Total Practice Bank Questions**: $\mathbf{200\text{ questions}}$.
3. **Reconciled Total**:
   $$\mathbf{31\text{ Mock Items}} + \mathbf{200\text{ Practice Questions}} = \mathbf{231\text{ Total Assessment Items}}$$
   *All audit documents, root README, and scorecards have been updated to reflect this unified 231-item census.*

---

## 2. Discrepancy 2: File Byte Size vs. Git Tree Records

### The Surface Conflict
* An earlier `FILE_INVENTORY.md` snapshot listed `06_MOCK_TESTS_QUESTION_BANK_AND_REVISION.md` at `202,265 bytes`.
* The GitHub tree and active disk recorded `~257,800 bytes`.

### Reconciled Cause & Resolution
* The `202,265 bytes` figure reflected an early un-enriched draft of Module 06 before the injection of comprehensive metadata blocks (`**Domain**: ... | **Topic**: ... | **Difficulty**: ... | **Question Type**: ... | **Est. Practice Time**: ... | **Skill Mapping**: ...`) into every single one of the 200 questions, and before detailed step-by-step mathematical derivations were added to Mocks 01–04.
* The file size on disk is now **~258 KB** (3,769 lines).
* All audit tables (`FILE_INVENTORY.md`, `FILE_BY_FILE_AUDIT.md`) have been refreshed with exact byte sizes verified directly from the active filesystem.

---

## 3. Discrepancy 3: Internal vs. Total Link Count Census

### The Surface Conflict
* `BROKEN_LINKS.md` previously cited *"69 internal markdown links checked"*.
* `VALIDATION_REPORT.md` cited *"Total Markdown Links: 86"*.
* Reviewers flagged this as an apparent contradictory link count.

### Reconciled Link Census & Dual Audit Methodology
The apparent discrepancy arose because two different scopes were historically evaluated:
1. **Core Governance & Navigation Baseline (Historical 69 / 86 Scope)**:
   * **Internal Relative File Links**: **35 links** connecting primary governance files (`README.md`: 20, `SELECTION_PROCESS.md`: 6, `STUDY_GUIDE.md`: 9).
   * **Internal Section Anchor Links**: **34 links** navigating within `01_APTITUDE_AND_ENGLISH_PREP.md` Table of Contents.
   * **Subtotal Internal Links**: $\mathbf{35} + \mathbf{34} = \mathbf{69\text{ Internal Links}}$.
   * **External Reference Links**: **17 links** referencing external sources in `SOURCES_AND_VERIFICATION.md`.
   * **Total Core Scope Links**: $\mathbf{69} + \mathbf{17} = \mathbf{86\text{ Total Links}}$.
2. **Comprehensive Package-Wide Audit (Full 27 Markdown Files Scope)**:
   * **Internal Relative File Links**: **62 links** (35 core governance + 27 in `audit/FILE_INVENTORY.md` master directory index).
   * **Internal Section Anchor Links**: **35 links** (34 in `01_APTITUDE_AND_ENGLISH_PREP.md` + 1 in `audit/RECONCILIATION_REPORT.md`).
   * **Subtotal Package Internal Links**: $\mathbf{62} + \mathbf{35} = \mathbf{97\text{ Local Internal Links}}$ (100% verified, 0 broken).
   * **External Reference Links**: **18 links** (17 in `SOURCES_AND_VERIFICATION.md` + 1 canonical arXiv citation in `04_ARTIFICIAL_INTELLIGENCE_AND_MACHINE_LEARNING.md`).
   * **Grand Total Package Links**: $\mathbf{97} + \mathbf{18} = \mathbf{115\text{ Total Markdown Links}}$.
*Both scopes are now formally documented: 69/86 reflects the core navigation baseline, and 97/115 reflects the exhaustive 27-file package crawler.*

---

## 4. Reconciliations of P0 & P1 Quality Issues

### P0: Placement Facts & Entity Governance
* **Compensation**: The ₹13,00,000 CTC package (₹10,00,000 fixed, ₹2,00,000 joining bonus, ₹1,00,000 variable) is explicitly bound to `[USER-PROVIDED PROFORMA]`. Documentation explicitly warns candidates that this package is specific to this campus proforma and must not be assumed universal across all Deloitte USI campus or lateral profiles.
* **Legal Entity Caveat**: The contracting corporate entity (*Deloitte Consulting India Private Limited* vs. *Deloitte Support Services India Pvt. Ltd.* vs. *Deloitte Touche Tohmatsu India LLP* / Deloitte India domestic) is explicitly tagged `[UNVERIFIED - PENDING PPT]`.
* **Branch Eligibility**: M.Tech Civil Engineering (Hydraulics and Water Resources Engineering - HWRE) eligibility is explicitly governed by the formal Job Notification Form (JNF) on the IIT Kanpur SPO portal and tagged `[UNVERIFIED - PENDING PPT]`.

### P0: Logic Puzzle Deductive Verification (Mock 01 Q1.6)
* The original puzzle contained an impossible constraint where all candidates were barred from Mumbai.
* Q1.6 problem premises and its comprehensive step-by-step solution key were refactored into an airtight 5-person, 5-city deductive puzzle with a unique consistent assignment.
* Standardized candidate character names to "Deepak" across both the question text and the step-by-step solution derivation, eliminating potential name collisions and ensuring strict adherence to candidate privacy standards.

### P1: Standalone Python Executability (Module 02)
* Added `from typing import List, Optional, Dict` and `class ListNode` to all 15 master coding problem solutions.
* Automated testing executes all 27 Python blocks in Module 02 with **100% pass rate (0 errors)**.

### P1: AI/ML & GenAI Technical Precision (Module 04)
* Deepened mathematical formulation of Transformer Scaled Dot-Product Self-Attention: injected full step-by-step derivation proving that dividing $q \cdot k$ by $\sqrt{d_k}$ scales the dot-product variance from $d_k$ back to 1 ($\text{Var}(q \cdot k / \sqrt{d_k}) = 1$), keeping values in the active, non-saturated linear region of the softmax function and preventing catastrophic vanishing gradients.
* Added vector indexing algorithms (Flat, IVF-PQ, HNSW) and distance metrics (Cosine, Dot product, Euclidean $L_2$, Manhattan $L_1$).
* Integrated the **TruLens RAG Triad** (Context Relevance, Groundedness, Answer Relevance) alongside the RAGAS framework.
* Detailed prompt security vectors (direct/indirect injection, jailbreaks, exfiltration) and enterprise defense guardrails (Llama Guard, NeMo Guardrails, regex output filtering).
* Corrected all corrupted LaTeX markup where form-feed (`\x0c`) and raw tab characters had inadvertently replaced `\frac` and `\text`.

### P1: Consulting Business Cases & Financial Arithmetic (Module 05)
* Expanded business cases to **8 complete cases**, including Case 8 on B2B SaaS Churn, LTV, CAC, and Customer Success capacity modeling, placed cleanly inside Section 2 before the Self-Assessment Checklist.
* Visibly tagged all financial and operational metrics in Cases 1–8 as `[SYNTHETIC CASE DATA]`.
* Validated financial formulas:
  * $\text{LTV} = (\text{Average ARR} \times \text{Gross Margin}) / \text{Churn Rate}$
  * $\text{DSO} = (\text{Accounts Receivable} / \text{Credit Sales}) \times 365$
  * $\text{ROI} = (\text{Net Financial Gain} / \text{Investment Cost}) \times 100\%$

### P1: Candidate Positioning & Academic Research Boundaries (Module 05 Section D)
* Refactored all 4 candidate project defense modules (Academic Bridge Deterioration ML Model, Streamflow Time-Series, Extreme Precipitation IDF, and OpenFOAM CFD).
* Strictly framed candidate work around postgraduate academic research, scientific computing pipelines (Python, NumPy, SciPy, Pandas), and numerical validation (Grid Convergence Index).
* Removed unverified production performance metrics (e.g. unqualified claims of 0.983 ROC-AUC on FHWA dataset), labeling all projects as `[ACADEMIC COMPUTATIONAL RESEARCH - PROTOTYPE BENCHMARK]`.
* Avoided false claims of commercial enterprise production deployment from academic prototypes.
