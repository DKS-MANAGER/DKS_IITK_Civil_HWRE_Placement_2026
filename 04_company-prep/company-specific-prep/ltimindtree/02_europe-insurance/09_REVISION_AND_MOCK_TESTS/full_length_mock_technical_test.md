# Full-Length Timed Technical Assessment (60 Minutes)
## 30 Domain MCQs + 2 Practical SQL Challenges + 1 Consulting Case Study

---

## Instructions
- Total Time: 60 Minutes
- Section A: 30 Multiple Choice Questions (30 Marks)
- Section B: 2 Complex SQL Queries (20 Marks)
- Section C: 1 Practical Business Requirements Scenario (25 Marks)
- Pass Benchmark: 75% (56 / 75 Marks)

---

## Section A: Multiple Choice Questions (Sample Excerpt)
*(Full 30 questions included with answer key in document)*

1. What is the status of an insurance policy during the dunning process before final cancellation?
   - A) Bound
   - B) In Default / Past Due [CORRECT]
   - C) Expired
   - D) Reinstated

2. Under Solvency II, what does SCR stand for?
   - A) Statutory Claims Reserve
   - B) Solvency Capital Requirement [CORRECT]
   - C) Standard Credit Rating
   - D) Systematic Catastrophe Retention

---

## Section B: Practical SQL Challenges
### Challenge: Find Top 3 Delayed Claims by Line of Business
Write a SQL query using window functions (`DENSE_RANK`) to identify the 3 claims with the highest elapsed days between `report_date` and `final_settlement_date` for each line of business.

---

## Section C: Business Requirements Case Study
### Scenario:
A European insurer wants to introduce an automated telematics discount on personal auto policies. Drivers with a monthly safety score above 85 receive a 15% discount on their renewal premium.
- **Task**: Author one complete User Story in standard INVEST format with 3 distinct scenarios written in Gherkin syntax (`Given-When-Then`), including edge cases.
