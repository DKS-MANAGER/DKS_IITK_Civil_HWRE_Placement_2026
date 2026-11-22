# Case 2: Improve Futurefactory Line Throughput (800 to 1,200 Units / Day)

> **Scenario Label:** `[HYPOTHETICAL CASE - SYNTHETIC DATA]`  
> **Mandate:** De-bottleneck Futurefactory General Assembly without adding new production lines or significant capital expenditure.

---

## 1. Problem Statement
Futurefactory Line 1 is operating at an output ceiling of **800 scooters per day** across two 8-hour shifts (16 operating hours total), despite a design nameplate capacity of 1,500 units/day. Upcoming festive demand requires a sustained run-rate of **1,200 units/day**. The Founder has assigned you to diagnose the governing constraint, eliminate line starvation, and reach 1,200 units/day within 45 days with zero major equipment capex.

---

## 2. Clarifying Questions & Boundary Conditions
1. *What is the operating time?* -> Two 8-hour shifts = 960 minutes = 57,600 seconds per day.
2. *What is the required Takt time?*
   - Current Takt (800 units): $57,600 / 800 = 72	ext{ seconds per unit}$.
   - Required Takt (1,200 units): $57,600 / 1,200 = 48	ext{ seconds per unit}$.
3. *Where is the physical bottleneck?* -> Line telemetry reveals Station 14 (Automated Battery Pack Marriage & Torque) has an average cycle time of **68 seconds**, gating the entire line!

---

## 3. MECE Issue Tree

```text
                           LINE THROUGHPUT SHORTFALL (800 -> 1,200 Units/Day)
                                                   |
         +-----------------------------------------+-----------------------------------------+
         |                                                                                   |
1. CYCLE TIME CONSTRAINT (Station 14)                                       2. LINE AVAILABILITY & MICRO-STOPPAGES
         |                                                                                   |
   +-----+-----+                                                               +-------------+-------------+
   |           |                                                               |                           |
EQUIPMENT DELAYS     DATA HANDSHAKE DELAYS                               AGV STARVATION              TOOL DOWNTIME
- Robotic alignment  - Synchronous MES logging                           - Buffer stockouts          - Pneumatic pressure drops
  vision retries       wait state (10s)                                    at station entry            and bit wear
- Sequential torque  - Tool interlock latency                              - Traffic dispatching
  spindle sequence
```

---

## 4. Hypotheses
- **H1:** Station 14's cycle time (68s) exceeds the required 48s Takt because mechanical operations that could run in parallel are executed sequentially.
- **H2:** Vision camera alignment failures on metallic pack surfaces force excessive optical retries.
- **H3:** Synchronous database handshakes with the plant MES server block robot release for 10 seconds per cycle.

---

## 5. Required Data & Telemetry Sources
1. **PLC Event Logs (Station 10 to Station 20):** High-frequency timestamp data for every micro-motion.
2. **OEE Breakdown Data:** Availability (A), Performance (P), and Quality (Q) per station.
3. **Buffer Occupancy Metrics:** In-process queue levels between Stations 12, 13, 14, and 15.

---

## 6. Analysis Methodology
1. **Takt-Cycle Time Time-and-Motion Study:** Video-recorded micro-motion analysis of Station 14 sub-tasks.
2. **Theory of Constraints (Goldratt TOC):** Subordinate all non-bottleneck workstations to Station 14's pace.
3. **SMED (Single-Minute Exchange of Die) Logic:** Convert internal cycle steps to external pre-staged tasks.

---

## 7. Quantitative Calculations & Engineering Trade-Offs

```text
Station 14 Micro-Motion Breakdown (Baseline: 68 seconds):
1. AGV docking and robotic pack pick: 14 seconds.
2. 2D Machine-vision dowel hole alignment: 8 seconds (optical reflections cause 2.1 retries on average).
3. Pneumatic scissor lift raises pack into frame cradle: 12 seconds.
4. Multi-spindle torque tool fastens 6 M8 bolts sequentially (3 bolts x 2 passes): 24 seconds.
5. MES database handshake verifying bolt torque curves: 10 seconds.
Total = 14 + 8 + 12 + 24 + 10 = 68 seconds.

Re-Engineered Parallel Station Architecture:
1. Pre-staging Battery on External Shuttle: While unit N is being fastened, AGV delivers unit N+1 onto an active pre-lift stage: Cycle impact drops from 14s to 4s.
2. Polarized High-Contrast Vision System: Polarized lens + structured laser light eliminates glare retries: Alignment drops from 8s to 2s.
3. Simultaneous 6-Spindle Smart Torque Head: Torque all 6 bolts simultaneously: Time drops from 24s to 9s.
4. Asynchronous Edge Buffering for MES: Log torque signatures to an edge industrial PC cache, handshake asynchronously: Delay drops from 10s to 1s.

Optimized Cycle Time: 4s + 2s + 12s + 9s + 1s = 28 seconds!
Governing Station now: Station 12 (Wiring routing) at 45 seconds (< 48s Takt requirement!).
```

---

## 8. Recommended Solution & Tactical Interventions
1. **Upgrade Station 14 Tooling:** Install 6-spindle simultaneous tightening head and polarized optical camera.
2. **Implement Asynchronous Edge Telemetry:** Decouple PLC cycle completion from enterprise cloud MES acknowledgment.
3. **Line Balancing:** Reassign two wiring clips from Station 12 to Station 11 to bring Station 12 cycle time from 45s down to 39s.

---

## 9. Implementation Roadmap (Phased Execution)
- **Week 1:** Software patch for asynchronous edge MES buffering; test on weekend maintenance shift.
- **Week 2:** Install polarized lens and lighting; reprogram vision algorithms.
- **Week 3:** Install 6-spindle parallel torque head and run offline calibration.
- **Week 4:** Line rebalancing and full 1,200 units/day speed run across both shifts.

---

## 10. Risks, Unintended Consequences & KPIs
- **Risks:** 
  1. Spindle torque cross-threading under simultaneous tightening (Mitigate with dynamic angle-monitoring sensors).
  2. Line starvation if AGV fleet runs low on battery (Mitigate with opportunistic AGV fast-charging floor pads).
- **Key Performance Indicators (KPIs):**
  - Daily Factory Output (Target: >= 1,200 units/day).
  - Station 14 Cycle Time (Target: <= 32 seconds).
  - General Assembly OEE (Target: >= 88%).

---

## 11. Executive-Level Presentation & Leadership Memo

```text
EXECUTIVE MEMO: FUTUREFACTORY OPERATIONS
TO: Bhavish Aggarwal, Founder & CEO
DATE: November 20, 2026
SUBJECT: Line 1 De-Bottlenecking to 1,200 Units/Day Execution Plan

EXECUTIVE SUMMARY:
Through micro-motion re-engineering of the governing bottleneck at Station 14 (Battery Marriage), we have reduced cycle time from 68 seconds to 28 seconds, comfortably surpassing the 48-second Takt time required for 1,200 units/day.

KEY INTERVENTIONS:
1. Parallelized multi-spindle torque fastening (6 bolts torqued concurrently vs sequentially).
2. Polarized optical alignment eliminating reflection-induced vision retries.
3. Asynchronous MES edge caching eliminating a 10-second server wait state.

FINANCIAL & OPERATIONAL IMPACT:
- Capex Required: Under Rs. 35 Lakh (minor tooling fixtures and optics; zero line expansion capex).
- Daily Output: Expands from 800 to 1,200 units/day (+50% capacity unlocked).
- Fixed Cost Dilution: Reduces factory overhead allocation by Rs. 1,850 per scooter.
- Time to Full Ramp: 28 Days.
```
