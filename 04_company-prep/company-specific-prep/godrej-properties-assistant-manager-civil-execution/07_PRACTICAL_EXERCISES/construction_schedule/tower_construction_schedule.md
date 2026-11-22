# Practical Exercise 2: Construction Schedule & CPM Delay Recovery
## G+10 Residential Tower Network Analysis, Critical Path & Schedule Crashing

> **Scope:** Master schedule calculation, forward/backward pass, float determination, and schedule crashing scenario.

---

## 1. Network Results Summary (Calculated via `schedule_calculations.py`)

- **Total Project Duration:** **334 Working Days** (~13.5 Calendar Months).
- **Critical Path Activities (Zero Float):**
  $$\text{A (15d)} \longrightarrow \text{B (30d)} \longrightarrow \text{C (10d)} \longrightarrow \text{D (20d)} \longrightarrow \text{E (25d)} \longrightarrow \text{F (14d)} \longrightarrow \text{G (80d)} \longrightarrow \text{J (60d)} \longrightarrow \text{K (40d)} \longrightarrow \text{L (25d)} \longrightarrow \text{M (15d)}$$
- **Non-Critical Activities with Float:**
  - Activity H (Terrace Floor): Total Float = **85 Days**
  - Activity I (External Facade): Total Float = **80 Days**

---

## 2. Delay Recovery Scenario (Crashing Analysis)

- **Scenario:** Superstructure Activity G slips by 12 days due to monsoon rainfall interruptions.
- **Crashing Strategy:** Crash Activity J (Internal Masonry & Plaster) by adding double shifts (cost slope Rs. 15,000/day) and Activity K (Tiling) by deploying auxiliary tilers (cost slope Rs. 18,000/day).
- **Outcome:** 12 days recovered without impacting contractual handover date M.
