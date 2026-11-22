# Full-Length Timed Technical Assessment (60 Minutes)
## 30 Domain MCQs + 2 Practical SQL Challenges + 1 Consulting Case Study

---

### Instructions for Candidate
- **Total Duration**: 60 Minutes
- **Structure**:
  - Section A: 30 Multiple Choice Questions (30 Marks, ~30 mins)
  - Section B: 2 Complex SQL Queries (20 Marks, ~15 mins)
  - Section C: 1 Practical Business Requirements Scenario (25 Marks, ~15 mins)
- **Passing Benchmark**: 75% (56 / 75 Marks)

---

### Section A: 30 Objective Multiple Choice Questions

1. **What is the status of an insurance policy during the dunning process before final cancellation for non-payment?**
- A) Bound
   - B) In Default / Past Due [CORRECT]
   - C) Expired
   - D) Reinstated
   -
   - *Correct Answer*: **B**
   - *Explanation*: During dunning, the policy is past due; the insurer issues warning notices before executing legal cancellation.

2. **Under European Solvency II, what does SCR stand for?**
- A) Statutory Claims Reserve
   - B) Solvency Capital Requirement [CORRECT]
   - C) Standard Credit Rating
   - D) Systematic Catastrophe Retention
   -
   - *Correct Answer*: **B**
   - *Explanation*: SCR is the primary quantitative regulatory capital requirement under Pillar 1.

3. **What is the formula for the Combined Ratio in P&C insurance?**
- A) Loss Ratio divided by Expense Ratio
   - B) Loss Ratio + Expense Ratio [CORRECT]
   - C) Incurred Losses / Gross Written Premium
   - D) Net Income / Total Assets
   -
   - *Correct Answer*: **B**
   - *Explanation*: $\text{Combined Ratio} = \text{Loss Ratio} + \text{Expense Ratio}$. A ratio $< 100\%$ indicates underwriting profitability.

4. **Which legal principle states that the insurer steps into the policyholder's legal rights to pursue recovery from an at-fault third party?**
- A) Indemnity
   - B) Subrogation [CORRECT]
   - C) Utmost Good Faith
   - D) Contribution
   -
   - *Correct Answer*: **B**
   - *Explanation*: Subrogation allows the insurer to recover paid indemnity costs from the liable third party.

5. **In Guidewire InsuranceSuite, which application manages policy quoting, binding, and mid-term endorsements?**
- A) ClaimCenter
   - B) PolicyCenter [CORRECT]
   - C) BillingCenter
   - D) ContactManager
   -
   - *Correct Answer*: **B**
   - *Explanation*: PolicyCenter is the core underwriting and policy contract administration engine.

6. **What is the difference between Case Reserves and IBNR?**
- A) Case reserves apply to life insurance; IBNR applies to property insurance.
   - B) Case reserves are set on individual known claims by adjusters; IBNR is an actuarial portfolio reserve for claims that occurred but are not yet reported. [CORRECT]
   - C) Case reserves are calculated by algorithms; IBNR is calculated by brokers.
   - D) There is no difference.
   -
   - *Correct Answer*: **B**
   - *Explanation*: Case reserves cover specific reported claims; IBNR covers claims that have occurred but not yet surfaced.

7. **In Agile requirements engineering, what does the 'E' in the INVEST criteria represent?**
- A) Executable
   - B) Estimable [CORRECT]
   - C) Enterprise
   - D) Event-driven
   -
   - *Correct Answer*: **B**
   - *Explanation*: In INVEST, E stands for Estimable (the development team must be able to estimate the story's effort).

8. **Which Gherkin syntax keyword defines the user action or event being tested?**
- A) GIVEN
   - B) WHEN [CORRECT]
   - C) THEN
   - D) AND
   -
   - *Correct Answer*: **B**
   - *Explanation*: GIVEN sets preconditions, WHEN triggers the user action, and THEN validates expected system outcomes.

9. **What does the term "Claims Leakage" represent?**
- A) Flood damage to basements
   - B) Dollars lost through claims handling inefficiencies, improper claim payouts, and missed subrogation recoveries. [CORRECT]
   - C) Software memory leaks in Guidewire
   - D) Policyholder premium defaults
   -
   - *Correct Answer*: **B**
   - *Explanation*: Claims leakage represents avoidable excess claim payout costs.

10. **How is the Loss Ratio mathematically defined?**
- A) Paid Claims / Written Premium
    - B) Incurred Losses (Paid + Change in Reserves + ALAE) / Net Earned Premium [CORRECT]
    - C) Underwriting Expenses / Total Assets
    - D) Operating Profit / Net Written Premium
    -
   - *Correct Answer*: **B**
   - *Explanation*: Incurred losses must be divided by earned premium because earned premium matches expired exposure.

11. **In Guidewire ClaimCenter, what entity represents a specific coverage obligation arising from a loss incident?**
- A) `PolicyPeriod`
    - B) `Exposure` [CORRECT]
    - C) `BillingPlan`
    - D) `ProducerCode`
    -
   - *Correct Answer*: **B**
   - *Explanation*: An `Exposure` links a physical loss incident to a specific coverage in the policy.

12. **What is the primary objective of User Acceptance Testing (UAT)?**
- A) Finding compiler syntax errors in code
    - B) Verifying that the software meets actual business operational needs and behaves correctly in business workflows, executed by business end-users. [CORRECT]
    - C) Performance testing of cloud servers
    - D) Writing unit tests in Java
    -
   - *Correct Answer*: **B**
   - *Explanation*: UAT validates operational fitness for production release.

13. **Which reinsurance treaty structure involves a fixed percentage sharing of all premiums and losses from dollar one?**
- A) Excess of Loss (XOL)
    - B) Quota Share [CORRECT]
    - C) Stop Loss
    - D) Catastrophe Bond
    -
   - *Correct Answer*: **B**
   - *Explanation*: Quota Share is a proportional reinsurance treaty where primary insurer and reinsurer split all premiums and losses at a fixed percentage.

14. **In BPMN 2.0, what does an Exclusive (XOR) gateway indicate?**
- A) All outgoing paths execute concurrently.
    - B) Exactly one outgoing branch path is selected based on conditional criteria. [CORRECT]
    - C) The workflow terminates immediately.
    - D) A manual database entry step.
    -
   - *Correct Answer*: **B**
   - *Explanation*: An XOR gateway routes token flow down exactly one mutually exclusive branch.

15. **What is a "Bordereau" in delegated authority and reinsurance?**
- A) A French wine served at executive dinners
    - B) A periodic summary transaction report of written policies, collected premiums, and paid claims submitted by a coverholder/broker to the carrier. [CORRECT]
    - C) A legal lawsuit demanding claim payment
    - D) An insurance license exam
    -
   - *Correct Answer*: **B**
   - *Explanation*: Bordereaux are periodic reporting spreadsheets or data feeds detailing underwriting and claims activity under delegated binding authorities.

16. **Under GDPR regulations in Europe, what category of claims data requires enhanced processing security and explicit legal basis?**
- A) Vehicle registration numbers
    - B) Special Category personal data (e.g., medical and health records in bodily injury claims) [CORRECT]
    - C) Postal codes
    - D) Corporate email addresses
    -
   - *Correct Answer*: **B**
   - *Explanation*: GDPR Article 9 designates biometric and health data as Special Category, requiring strict security safeguards.

17. **What is the "Make Whole" doctrine in insurance claims subrogation?**
- A) The insurer must pay double damages to the claimant.
    - B) The insured must be fully compensated for their loss (including deductible reimbursement) before the insurer can retain subrogation recovery funds. [CORRECT]
    - C) The body shop must replace every part with brand-new parts.
    - D) The policyholder must pay back the insurer if they get a promotion.
    -
   - *Correct Answer*: **B**
   - *Explanation*: The Make Whole doctrine ensures the policyholder's out-of-pocket deductible is refunded first from third-party recovery proceeds.

18. **In SQL, which clause filters rows before aggregation occurs?**
- A) `HAVING`
    - B) `WHERE` [CORRECT]
    - C) `QUALIFY`
    - D) `ORDER BY`
    -
   - *Correct Answer*: **B**
   - *Explanation*: `WHERE` filters rows prior to `GROUP BY`; `HAVING` filters aggregated groups.

19. **What is a Constructive Total Loss?**
- A) A loss during building construction
    - B) When repair costs plus salvage value equal or exceed the actual cash value of the insured asset. [CORRECT]
    - C) A total loss that is unproven
    - D) An administrative error
    -
   - *Correct Answer*: **B**
   - *Explanation*: When repairs are uneconomical, the vehicle or property is declared a constructive total loss.

20. **What is the difference between Direct Billing and Agency Billing in BillingCenter?**
- A) Direct billing invoices the policyholder directly; Agency billing invoices the broker/agency who remits bulk consolidated payments. [CORRECT]
    - B) Direct billing is free; Agency billing incurs fees.
    - C) Direct billing is only for commercial accounts.
    - D) There is no distinction.
    -
   - *Correct Answer*: **A**
   - *Explanation*: Direct billing interfaces with the insured; Agency billing interfaces with brokers collecting premiums from clients.

21. **What is Pure Premium in actuarial science?**
- A) Premium after deducting broker commission
    - B) Loss Frequency multiplied by Loss Severity [CORRECT]
    - C) Premium paid in gold
    - D) Total corporate revenue
    -
   - *Correct Answer*: **B**
   - *Explanation*: Pure premium is the expected loss cost per exposure unit before expense and profit loadings.

22. **What does a Requirements Traceability Matrix (RTM) accomplish?**
- A) Tracks employee vacation hours
    - B) Bi-directionally links business requirements to functional specifications, user stories, test cases, and defects. [CORRECT]
    - C) Computes software depreciation
    - D) Draws wireframe screens
    -
   - *Correct Answer*: **B**
   - *Explanation*: An RTM ensures complete requirements coverage and prevents scope gaps.

23. **What is an "Occurrence" policy trigger compared to a "Claims-Made" trigger?**
- A) Occurrence covers losses that happened during the policy term regardless of when reported; Claims-Made covers claims formally filed during the policy term. [CORRECT]
    - B) Occurrence applies only to natural disasters.
    - C) Claims-Made policies never expire.
    - D) There is no difference in liability law.
    -
   - *Correct Answer*: **A**
   - *Explanation*: Occurrence policies link coverage to the accident date; Claims-Made links coverage to the formal reporting date.

24. **In Catastrophe Risk Modeling, what is an Annual Exceedance Probability (AEP) curve?**
- A) A chart tracking annual employee turnover
    - B) A probability curve showing the likelihood that a given financial loss threshold will be equaled or exceeded in any single year. [CORRECT]
    - C) A map of airline flight paths
    - D) A projection of future stock dividends
    -
   - *Correct Answer*: **B**
   - *Explanation*: AEP represents the probability of exceeding loss thresholds (e.g., 1% AEP = 100-year event).

25. **What is the primary benefit of Straight-Through Processing (STP) in claims?**
- A) Increasing paperwork volume
    - B) Slashing claims settlement cycle time and administrative handling expenses for simple, low-risk claims. [CORRECT]
    - C) Eliminating the need for reinsurance
    - D) Guaranteeing zero fraud
    -
   - *Correct Answer*: **B**
   - *Explanation*: STP automates adjudication and payout for low-risk claims without manual adjuster intervention.

26. **What is the difference between a Deductible and a Franchise?**
- A) A deductible is deducted from every loss payout; a franchise pays 100% of the loss if the loss exceeds the franchise threshold amount. [CORRECT]
    - B) A deductible is optional; a franchise is illegal.
    - C) A franchise applies only to fast-food restaurants.
    - D) There is no functional difference.
    -
   - *Correct Answer*: **A**
   - *Explanation*: Deductibles always reduce payouts; franchises disappear once losses cross the threshold.

27. **What is unearned premium?**
- A) Premium collected for coverage periods that have not yet elapsed. [CORRECT]
    - B) Commission earned by dishonest agents
    - C) Premium paid with bad checks
    - D) Government subsidies
    -
   - *Correct Answer*: **A**
   - *Explanation*: Unearned premium represents liability on the carrier's balance sheet for unexpired coverage.

28. **In Black-Box Testing, what does Boundary Value Analysis (BVA) test?**
- A) The boundary walls of the corporate building
    - B) The extreme edges of input equivalence partitions where software defects cluster. [CORRECT]
    - C) Network firewall boundaries
    - D) Database storage volume limits
    -
   - *Correct Answer*: **B**
   - *Explanation*: BVA evaluates boundary extremes (e.g., min, min+1, max-1, max).

29. **What does the acronym ALAE stand for in insurance claims accounting?**
- A) Automated Loss Allocation Engine
    - B) Allocated Loss Adjustment Expenses [CORRECT]
    - C) Annual Liability Account Equity
    - D) Actuarial Lifetime Annuity Estimate
    -
   - *Correct Answer*: **B**
   - *Explanation*: ALAE includes defense legal costs and independent appraiser fees directly tied to a specific claim.

30. **What is the primary function of ACORD standards in modern insurance IT?**
- A) Enforcing corporate employee dress codes
    - B) Providing standardized electronic data models and XML/JSON messages for seamless industry-wide system integration. [CORRECT]
    - C) Calculating vehicle engine displacement
    - D) Rating commercial property mortgages
    -
   - *Correct Answer*: **B**
   - *Explanation*: ACORD standardizes insurance data formats across carriers, brokers, and software platforms.
### Section B: Practical SQL Challenges

#### SQL Problem 1: Combined Ratio by Line of Business
Write a SQL query calculating Loss Ratio, Expense Ratio, and Combined Ratio for calendar year 2025.
```sql
WITH losses AS (
    SELECT
        line_of_business_id,
        SUM(paid_losses + case_reserves + alae_expenses) AS total_incurred_losses
    FROM claims_ledger
    WHERE accounting_year = 2025
    GROUP BY line_of_business_id
),
premiums AS (
    SELECT
        line_of_business_id,
        SUM(earned_premium) AS total_earned_premium,
        SUM(written_premium) AS total_written_premium,
        SUM(underwriting_expenses) AS total_expenses
    FROM premium_ledger
    WHERE accounting_year = 2025
    GROUP BY line_of_business_id
)
SELECT
    lob.lob_name,
    p.total_earned_premium,
    l.total_incurred_losses,
    ROUND(100.0 * l.total_incurred_losses / NULLIF(p.total_earned_premium, 0), 2) AS loss_ratio_pct,
    ROUND(100.0 * p.total_expenses / NULLIF(p.total_written_premium, 0), 2) AS expense_ratio_pct,
    ROUND(
        (100.0 * l.total_incurred_losses / NULLIF(p.total_earned_premium, 0)) +
        (100.0 * p.total_expenses / NULLIF(p.total_written_premium, 0)), 
        2
    ) AS combined_ratio_pct
FROM line_of_business lob
JOIN premiums p ON lob.id = p.line_of_business_id
LEFT JOIN losses l ON lob.id = l.line_of_business_id
ORDER BY combined_ratio_pct DESC;
```

#### SQL Problem 2: Identify Claims Aging Past 90 Days with Reserves > €10,000
```sql
SELECT
    claim_id,
    policy_number,
    date_of_loss,
    CURRENT_DATE - date_of_loss AS days_open,
    outstanding_reserve_eur,
    adjuster_id
FROM claims_master
WHERE claim_status = 'OPEN'
  AND (CURRENT_DATE - date_of_loss) > 90
  AND outstanding_reserve_eur > 10000.00
ORDER BY outstanding_reserve_eur DESC;
```

---

### Section C: Business Requirements Case Study

#### Scenario: Telematics Renewal Discount Specification
A European insurer wants to introduce an automated telematics discount on personal auto policies. Drivers with a monthly safety score above 85 receive a 15% discount on their renewal premium.

#### Deliverable 1: Agile User Story (INVEST Format)
**Story Title**: Automated Telematics Safety Score Renewal Discount  
**Story ID**: `INS-PC-402`  
**Description**:  
As a Personal Auto Policyholder enrolled in the Telematics Program,  
I want my renewal premium quote to automatically incorporate a 15% safe driver discount when my verified 90-day safety score exceeds 85,  
So that I am financially rewarded for low-risk driving behavior without manual broker intervention.

#### Deliverable 2: Acceptance Criteria in Gherkin Syntax
```gherkin
Feature: Telematics Renewal Premium Discount Rating

  Scenario 1: Policyholder qualifies for telematics discount
    Given a personal auto policy is entering its renewal quoting window (45 days before expiration)
    And the policyholder is enrolled in the telematics driving program
    When the telematics rating service calculates a 90-day average safety score of 88.5
    Then Guidewire PolicyCenter shall apply the "SAFE_DRIVER_15" discount rating factor (0.85 multiplier) to base premium
    And display "15% Telematics Safe Driver Discount Applied" on the renewal quote schedule.

  Scenario 2: Policyholder does not qualify due to low safety score
    Given a personal auto policy is entering its renewal quoting window
    When the telematics rating service calculates a 90-day average safety score of 74.0
    Then Guidewire PolicyCenter shall calculate base renewal premium without the safe driver discount
    And include an explanatory message on the renewal notice indicating the qualification threshold is 85.

  Scenario 3: Missing telematics data (edge case)
    Given a personal auto policy is entering its renewal quoting window
    When the telematics service reports fewer than 300 total kilometers driven over the 90-day observation window
    Then Guidewire PolicyCenter shall flag the account as "INSUFFICIENT_TELEMATICS_EXPOSURE"
    And default to standard renewal rating without penalty or discount, routing a notification to the policyholder.
```
