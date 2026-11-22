# High-Yield Revision Cheat Sheet: LTIMindtree Europe Insurance
## Comprehensive Rapid Memory Reference: Ratios, Principles, BPMN Symbols, Guidewire Entities & SQL Patterns

---

### 1. Core Financial & Actuarial Formulas

```
+---------------------------------------------------------------------------------------------------+
| 1. COMBINED RATIO (PRIMARY P&C PROFITABILITY BENCHMARK):                                          |
|    • Loss Ratio %    = [Incurred Losses (Paid + Reserve Changes + ALAE) / Net Earned Premium] * 100|
|    • Expense Ratio % = [Underwriting Acquisition + Operating Expenses / Net Written Premium] * 100|
|    • Combined Ratio  = Loss Ratio + Expense Ratio                                                 |
|      -> Combined Ratio < 100%: Underwriting Profit                                               |
|      -> Combined Ratio = 100%: Break-even Underwriting                                            |
|      -> Combined Ratio > 100%: Underwriting Loss (Relies on Investment Float to survive)          |
+---------------------------------------------------------------------------------------------------+
| 2. ACTUARIAL RATEMAKING & RESERVING:                                                             |
|    • Pure Premium = Loss Frequency * Loss Severity = (Claims / Exposures) * (Loss $ / Claims)     |
|    • Gross Premium = Pure Premium / (1 - Expense Ratio - Target Profit Margin)                    |
|    • Pro-Rata Earned Premium = Annual Written Premium * (Days Expired / 365)                      |
|    • Unearned Premium Reserve (UPR) = Written Premium - Cumulative Earned Premium                 |
|    • Ultimate Losses = Cumulative Reported Losses * Age-to-Age Link Ratio Factors (Chain Ladder)  |
|    • IBNR (Incurred But Not Reported) = Projected Ultimate Losses - Current Incurred Losses       |
+---------------------------------------------------------------------------------------------------+
| 3. SOLVENCY II CAPITAL ADEQUACY:                                                                  |
|    • SCR Coverage Ratio % = [Eligible Own Funds (EOF) / Solvency Capital Requirement (SCR)] * 100 |
|      -> Target: > 130% (Healthy Buffer); Minimum Legal Compliance: >= 100%                        |
|    • 1-in-200 Year Value-at-Risk (VaR): Calibrated to 99.5% confidence over 1-year horizon       |
+---------------------------------------------------------------------------------------------------+
```

---

### 2. The 5 Foundational Legal Principles of Insurance

1. **Principle of Indemnity**:
   - The insurer restores the insured to their exact pre-loss financial condition.
   - The insured cannot profit or financially gain from a claim payment.
   - Exception: Life Insurance and Valued Policies (marine art/specials) are non-indemnity contracts.
2. **Utmost Good Faith (*Uberrimae Fidei*)**:
   - Both parties must disclose all material facts honestly, fully, and without concealment.
   - Misrepresentation or non-disclosure of material risk voids the contract *ab initio*.
3. **Insurable Interest**:
   - The policyholder must face real, direct pecuniary/financial loss if the insured property or life is damaged.
   - Property Insurance: Must exist at contract inception AND at the time of loss.
   - Life Insurance: Must exist strictly at contract inception.
4. **Subrogation**:
   - Upon paying indemnity, the insurer assumes the policyholder's legal rights to pursue recovery from the negligent third party.
   - Governed by the "Make Whole" doctrine: the policyholder's deductible is reimbursed first from third-party proceeds.
5. **Proximate Cause (*Causa Proxima*)**:
   - The dominant, efficient, and active cause that sets in motion an unbroken chain of events leading directly to the loss.
   - Used to adjudicate whether an insured peril or an excluded peril is responsible for the damage.

---

### 3. P&C Operational Lifecycles: Policy vs Claims

```
========================================================================================
                         THE END-TO-END POLICY LIFECYCLE
========================================================================================
1. SUBMISSION   -> Broker/Customer submits risk application with exposure data.
2. UNDERWRITING -> Automated rule engine / underwriter assesses COPE, applies knock-out rules.
3. QUOTATION    -> Pure premium calculated, expense loadings added, formal quote generated.
4. BINDING      -> Policy bound, PolicyPeriod contract created, schedule sent to BillingCenter.
5. ENDORSEMENT  -> Mid-term adjustments (vehicle changes, address updates) processed pro-rata.
6. RENEWAL      -> Policy reviewed 45 days before expiry, claims history audited, re-rated.
========================================================================================

========================================================================================
                         THE END-TO-END CLAIMS LIFECYCLE
========================================================================================
1. FNOL         -> First Notice of Loss captured via portal/app; Date of Loss recorded.
2. TRIAGE       -> Rule engine classifies claim: Straight-Through Processing (STP) vs Adjuster.
3. VERIFICATION -> System checks active policy coverage and exclusions at Date of Loss.
4. RESERVING    -> Case reserve immediately established for indemnity and ALAE expenses.
5. ADJUDICATION -> Damage appraiser estimate reviewed; fraud risk score evaluated.
6. SETTLEMENT   -> Indemnity payment disbursed minus deductible via BillingCenter/EFT.
7. SUBROGATION  -> Third-party recovery pursued; salvage vehicle wreckage auctioned.
========================================================================================
```

---

### 4. Guidewire InsuranceSuite Architecture & Key Entities

| Application | Core Role | Core Data Entities | Key Integration Touchpoints |
| :--- | :--- | :--- | :--- |
| **PolicyCenter** | Underwriting, contract admin, rating, binding, endorsements, renewals | `PolicyPeriod`, `Job` (Submission, Change, Renewal), `LineOfBusiness`, `Coverage` | Pushes billing schedules to BillingCenter via `BillingSystemPlugin`. Calls rating engines. |
| **ClaimCenter** | Loss intake (FNOL), triage, case reserving, adjudication, payments, recovery | `Claim`, `Incident` (Vehicle/Injury), `Exposure`, `ReserveLine`, `Transaction` | Calls PolicyCenter's `PolicySearch` to verify active coverages at Date of Loss. |
| **BillingCenter** | Invoicing, direct/agency billing, payment allocations, dunning, commission | `Account`, `Invoice`, `PaymentPlan`, `ProducerCode`, `DunningLetter` | Receives policy invoices from PolicyCenter; disburses claims checks from ClaimCenter. |

---

### 5. IT Business Analysis Frameworks & Gherkin Standards

- **BRD vs FRD**:
  - **BRD**: Focuses on business problem, commercial objectives, scope, BPMN workflows, and ROI.
  - **FRD**: Focuses on software functional behavior, data dictionaries, API payloads, UI wireframes, and error handling.
- **INVEST User Story Criteria**:
  - **I**ndependent: Can be developed and delivered separately.
  - **N**egotiable: Open to collaboration between product owner and developers.
  - **V**aluable: Delivers clear business value to the end user.
  - **E**stimable: Development team can estimate required story points.
  - **S**mall: Fits comfortably within a single 2-week sprint.
  - **T**estable: Accompanied by clear, verifiable acceptance criteria.
- **Gherkin Acceptance Criteria Template**:
  ```gherkin
  Scenario: Automated STP claim approval for minor windshield damage
    Given a policyholder files a comprehensive auto glass claim
    And the repair estimate is under €500
    When the fraud score is below 5.0 and the policy is in force
    Then ClaimCenter shall approve the claim automatically via STP
    And disburse payment directly to the certified glass repair network.
  ```

---

### 6. Essential SQL Patterns for Insurance Analytics

#### Pattern 1: Combined Ratio Calculation
```sql
SELECT
    lob.lob_name,
    ROUND(100.0 * SUM(c.paid_losses + c.reserves + c.alae) / NULLIF(SUM(p.earned_premium), 0), 2) AS loss_ratio,
    ROUND(100.0 * SUM(p.underwriting_expenses) / NULLIF(SUM(p.written_premium), 0), 2) AS expense_ratio,
    ROUND(
        (100.0 * SUM(c.paid_losses + c.reserves + c.alae) / NULLIF(SUM(p.earned_premium), 0)) +
        (100.0 * SUM(p.underwriting_expenses) / NULLIF(SUM(p.written_premium), 0)), 2
    ) AS combined_ratio
FROM line_of_business lob
JOIN premium_ledger p ON lob.id = p.lob_id
LEFT JOIN claims_ledger c ON lob.id = c.lob_id
GROUP BY lob.lob_name;
```

#### Pattern 2: Claims Aging Cohort Bucketing
```sql
SELECT
    CASE
        WHEN CURRENT_DATE - date_of_loss <= 30 THEN '00-30 Days'
        WHEN CURRENT_DATE - date_of_loss <= 60 THEN '31-60 Days'
        WHEN CURRENT_DATE - date_of_loss <= 90 THEN '61-90 Days'
        ELSE '90+ Days (Aged)'
    END AS aging_cohort,
    COUNT(claim_id) AS open_claims,
    SUM(outstanding_case_reserve) AS total_reserve_liability
FROM claims_master
WHERE claim_status = 'OPEN'
GROUP BY 1
ORDER BY 1;
```

---

### 7. European Market & Regulatory Standards Reference

- **Solvency II (Directive 2009/138/EC)**:
  - *Pillar 1*: Quantitative balance sheet (SCR calibrated at 99.5% 1-year VaR; MCR threshold).
  - *Pillar 2*: Qualitative governance, risk management, and mandatory annual ORSA report.
  - *Pillar 3*: Supervisory reporting (RSR) and public disclosure (SFCR).
- **Lloyd's of London & Blueprint Two**:
  - The London market transformation shifting subscription specialty insurance from paper processing to digital data placement.
  - Utilizes the **Core Data Record (CDR)** conforming to ACORD standards and automated central settlement (CAS).
- **GDPR in Claims**:
  - Bodily injury health records are classified as Special Category personal data (Article 9).
  - Claims systems require role-based access control (RBAC), end-to-end encryption, and automated data masking upon expiration of statutory limitation periods.
