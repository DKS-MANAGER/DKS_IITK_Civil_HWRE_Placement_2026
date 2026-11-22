# Case 4: Reduce After-Sales Service Turnaround Time (TAT)

> **Scenario Label:** `[HYPOTHETICAL CASE - SYNTHETIC DATA]`  
> **Mandate:** Slash service bay Turnaround Time (TAT) from 9.2 days to under 48 hours across the national service network.

---

## 1. Problem Statement
Rapid sales expansion without proportional service infrastructure has led to acute service backlogs across Ola Electric's 850+ service centers. Nationwide average service Turnaround Time (TAT) has escalated to **9.2 days**, with over 18,000 customer vehicles stranded in service center yards. This has generated severe customer dissatisfaction, negative social media sentiment, and regulatory scrutiny. The Founder has directed your taskforce to formulate a decisive operational plan to collapse network TAT to **under 48 hours** within 60 days.

---

## 2. Clarifying Questions & Boundary Conditions
1. *What constitutes TAT?* -> Time elapsed from vehicle check-in at the service hub to customer notification of job card closure and vehicle readiness.
2. *Where is time currently spent?* -> Waiting for spare parts (4.8 days) + Waiting for available technician bay (3.1 days) + Active repair time (1.3 days) = 9.2 days.
3. *Is hiring additional technicians allowed?* -> Yes, but certified EV technicians are scarce in Tier-2/3 towns; optimizing existing technician productivity is paramount.

---

## 3. MECE Issue Tree

```text
                              SERVICE NETWORK TAT COLLAPSE (9.2 Days -> <48 Hours)
                                                       |
         +---------------------------------------------+---------------------------------------------+
         |                                                                                           |
1. SPARE PARTS AVAILABILITY & LOGISTICS (4.8 Days)                         2. SERVICE BAY & TECHNICIAN BOTTLENECK (4.4 Days)
         |                                                                                           |
   +-----+-----+                                                                               +-----+-----+
   |           |                                                                               |           |
RDC OUT-OF-STOCK   COURIER & HUB TRANSIT DELAY                                           BAY CONGESTION      DIAGNOSTIC BOTTLENECK
- Critical SKUs    - LTL freight takes 3-5 days                                          - Minor repairs     - Technicians spend 3 hrs
  (MCU, harness,     from Hosur central warehouse                                          block bays for      troubleshooting electrical
  throttle) missing  to northern service hubs                                              days waiting        faults without guided
  at city hubs                                                                             for approval        automated diagnostics
```

---

## 4. Hypotheses
- **H1:** Over 50% of TAT delay is non-value-added waiting time for critical replacement SKUs due to lack of localized forward-deployed inventory.
- **H2:** Minor scheduled maintenance (brake pads, tire change, software flash) is mixed with major teardowns (battery replacement, frame alignment), choking service bay flow.
- **H3:** Lack of guided diagnostic tools forces technicians to rely on manual trial-and-error wire probing, tripling active diagnostic time.

---

## 5. Required Data & Telemetry Sources
1. **DMS (Dealer Management System) Job Card Logs:** 50,000 repair records detailing check-in, diagnosis, parts requisition, parts receipt, and delivery timestamps.
2. **Spare Parts Fill Rate & Inventory Velocity:** SKU-level inventory at Central Warehouse (Hosur), 4 Regional Distribution Centers, and 850 Service Centers.
3. **Telematics Vehicle DTC (Diagnostic Trouble Codes):** Pre-ingested vehicle fault codes captured via MoveOS cloud telemetry.

---

## 6. Analysis Methodology
1. **Value Stream Mapping (VSM):** Map every hour of the 9.2-day vehicle journey; separate value-added wrench time from wait states.
2. **ABC/XYZ Spare Parts Categorization:** Segment SKUs by demand predictability and criticality to vehicle drivability.
3. **Queuing Theory (M/M/c Model):** Optimize technician staffing and service bay routing based on Poisson arrival rates.

---

## 7. Quantitative Calculations & Operational Insights

```text
Current Value Stream Timeline (9.2 Days = 220.8 Hours):
- Vehicle Arrival & Yard Wait: 18.0 Hours (Unprocessed queue).
- Manual Diagnostic Inspection: 6.5 Hours.
- Spare Part Order & Transit Wait from RDC: 115.2 Hours (4.8 Days) *** 52% of total delay! ***
- Service Bay Scheduling Wait: 56.4 Hours (2.35 Days).
- Active Wrench Work: 14.2 Hours.
- Final Quality Check & Customer Intimation: 10.5 Hours.
Total Time = 220.8 Hours (9.2 Days). Value-Added Ratio = 14.2 / 220.8 = 6.4%!

Operational Restructuring Levers:
1. Fast-Track "Quick-Lane" Triage:
   - 42% of tickets are minor (<2 hours: mirrors, brake adjustments, software reflash).
   - Segregate into dedicated "Quick Service Lanes" operating like Formula 1 pit stops: TAT = 90 Minutes.
2. Auto-Replenished Hub Spare Parts Kits (Top 25 Critical SKUs):
   - Forward deploy 7-day buffer stock of top 25 SKUs (BMS, MCU, throttle sensor, relays, harness) at all 850 hubs.
   - Slashes parts transit wait from 115.2 hours to ZERO (Immediate shelf pick).
3. MoveOS Automated Pre-Arrival Diagnostics:
   - Vehicle uploads DTC error codes to service center DMS 2 hours before customer arrives.
   - Technician receives pre-assigned parts and diagnostic roadmap before vehicle reaches bay.
   - Diagnostic time drops from 6.5 hours to 30 minutes.

Optimized Value Stream:
Arrival/Triage (1h) + Pre-Diagnosis (0.5h) + Immediate Parts Pick (0.2h) + Bay Wrench (4.5h) + QC (1h) = 7.2 Hours for minor; 34.0 Hours for major overhauls.
Network-Weighted Average TAT = 26.5 Hours (< 48-Hour Target!).
```

---

## 8. Recommended Solution & Tactical Interventions
1. **Create 4 Regional Super-Hubs:** Establish bonded warehouses with express air-cargo courier tie-ups (BlueDart/Delhivery) guaranteeing 12-hour parts replenishment.
2. **Implement Two-Tier Service Architecture:** Quick-Lane Bays (minor service, <2h TAT) separated from Overhaul Bays (battery/motor swaps).
3. **Deploy MoveOS AI Diagnostic Assistant:** Automated tablet app guiding technicians step-by-step through electrical fault trees based on vehicle telemetry logs.

---

## 9. Implementation Roadmap (Phased Execution)
- **Weeks 1â€"2:** Forward-deploy Top 25 SKU inventory kits to all 850 service centers; establish regional buffer stock.
- **Weeks 3â€"4:** Roll out physical floor re-layout: dedicate 2 bays per center to Fast-Track Quick Service.
- **Weeks 5â€"6:** Train all service technicians on the MoveOS tablet diagnostic workflow; enforce 48-hour SLA dash in Founder's War Room.
- **Weeks 7â€"8:** Full nationwide audit; penalize hub managers with backlog > 72 hours.

---

## 10. Risks, Unintended Consequences & KPIs
- **Risks:** 
  1. Increased working capital tie-up from forward-deployed spare parts inventory (Mitigate via consignment inventory agreements with Tier-1 component suppliers).
  2. Parts hoarding by large metro hubs starving smaller regional centers (Mitigate via centralized automated algorithmic allocation).
- **Key Performance Indicators (KPIs):**
  - Network Average Service TAT (Target: <= 48 Hours).
  - Same-Day Turnaround % for Minor Repairs (Target: >= 85%).
  - 30-Day Customer Repeat Complaint Rate (Target: < 3.0%).

---

## 11. Executive-Level Presentation & Leadership Memo

```text
EXECUTIVE MEMO: CUSTOMER EXPERIENCE & AFTER-SALES
TO: Bhavish Aggarwal, Founder & CEO
DATE: November 20, 2026
SUBJECT: 48-Hour Service Turnaround Time (TAT) Transformation Plan

EXECUTIVE SUMMARY:
We have diagnosed the 9.2-day service bottleneck: 52% of the delay is waiting for spare parts to arrive from Hosur, and 25% is minor repairs blocking bays. By forward-deploying Top 25 SKU safety stock and separating Quick-Lanes, we collapse average TAT to 26.5 hours within 60 days.

THREE CORE INTERVENTIONS:
1. Top 25 Critical SKU Forward Deployment: Slashes parts wait from 4.8 days to instant shelf availability.
2. Quick-Service Pit Stops: Diverts 42% of vehicle inflow away from main bays, resolving minor issues in <90 mins.
3. Telemetry Pre-Diagnosis: MoveOS streams DTC error codes ahead of vehicle arrival, cutting bay diagnosis to 30 mins.

WORKING CAPITAL & FINANCIAL IMPACT:
- Spare Parts Inventory Capex: Rs. 24 Crore (one-time working capital buffer across 850 centers).
- Operational Savings: Slashes customer loaner scooter vouchers and escalation logistics by Rs. 8.2 Cr/month.
- NPS Uplift: Forecasted customer service satisfaction recovery from +14 to +55 within one quarter.
```
