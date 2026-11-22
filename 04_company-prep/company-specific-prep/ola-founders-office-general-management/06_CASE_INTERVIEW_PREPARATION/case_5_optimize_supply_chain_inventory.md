# Case 5: Optimize Supply Chain Inventory & Working Capital

> **Scenario Label:** `[HYPOTHETICAL CASE - SYNTHETIC DATA]`  
> **Mandate:** Release Rs. 350 Crore in trapped working capital by reducing Days of Inventory Outstanding (DIO) from 64 days to 38 days.

---

## 1. Problem Statement
Ola Electric's rapid manufacturing scale-up has resulted in an inflated working capital cycle, with **Days of Inventory Outstanding (DIO) reaching 64 days**, compared to automotive best-in-class benchmarks of 25-35 days. Over **Rs. 920 Crore of cash** is immobilized in raw materials, cell buffer stocks, work-in-progress (WIP), and finished goods across Futurefactory and regional depots. The Chief Financial Officer and Founder have tasked the Founder's Office with liberating **Rs. 350+ Crore in operating cash flow** within 90 days by compressing DIO to **38 days** without triggering production line starvation.

---

## 2. Clarifying Questions & Boundary Conditions
1. *What is the breakdown of the Rs. 920 Crore inventory?*
   - Imported Battery Cells (NMC 2170): Rs. 380 Crore (41%).
   - Other Raw Materials & Mechanical Components: Rs. 260 Crore (28%).
   - Work-in-Progress (WIP in assembly lines & paint shop): Rs. 90 Crore (10%).
   - Finished Goods (Vehicles at factory yard & regional transit): Rs. 190 Crore (21%).
2. *Can line stoppage risk be tolerated?* -> Zero stockout tolerance on production-critical components. Safety stock must be determined dynamically using stochastic lead-time modeling.
3. *What is the cost of capital?* -> Weighted Average Cost of Capital (WACC) is 12.5% per annum.

---

## 3. MECE Issue Tree

```text
                           WORKING CAPITAL LIBERATION (Rs. 350 Cr Cash Extraction)
                                                     |
         +-------------------------------------------+-------------------------------------------+
         |                                                                                       |
1. RAW MATERIALS & BATTERY CELLS (Rs. 220 Cr Reduction)                     2. WIP & FINISHED GOODS (Rs. 130 Cr Reduction)
         |                                                                                       |
   +-----+-----+                                                                           +-----+-----+
   |           |                                                                           |           |
CELL SOURCING PIPELINE   LOCAL SUPPLIER VMI                                          WIP QUEUE REDUCTION   FINISHED VEHICLE
- Shift from 60-day      - Shift structural stampings,                               - Slashes paint shop  PULL SYSTEM
  ocean transit bulk       wiring, and plastics to                                     buffer from 3,500   - Build-to-Order (BTO)
  orders to weekly air/    Vendor-Managed Inventory                                    to 800 bodies         replaces speculative
  staggered container      (Consignment stock,                                                               production pushes to
  releases                 payment on consumption)                                                           regional warehouses
```

---

## 4. Hypotheses
- **H1:** Massive 60-day cell safety stocks are held because international cell suppliers require large batch orders and ocean freight introduces high lead-time variance.
- **H2:** Domestic mechanical suppliers ship in monthly bulk batches rather than daily Just-In-Time (JIT) milk runs due to outdated purchase ordering contracts.
- **H3:** Finished scooters are manufactured to forecast rather than actual dealer/app orders, leaving 12,000+ units idling in regional stockyards.

---

## 5. Required Data & Telemetry Sources
1. **SAP / ERP Inventory Master:** SKU-level inventory holdings, unit costs, historical standard deviations of lead time ($\sigma_{LT}$), and daily consumption ($\sigma_{D}$).
2. **In-Transit Shipping Telemetry:** Bill of Lading manifests, customs clearance durations at Chennai port, and inland transit times.
3. **Retail Order Backlog Data:** Real-time customer bookings and geographical delivery requests from the Ola consumer application.

---

## 6. Analysis Methodology
1. **Multi-Echelon Inventory Optimization (MEIO):** Recalculate dynamic safety stocks across factory, central warehouse, and regional hubs at a 99.5% service level.
2. **Economic Order Quantity (EOQ) & Total Cost of Ownership:** Balance shipment freight economies against holding cost ($H = 12.5\% 	imes C$).
3. **Little's Law Analysis:** $L = \lambda 	imes W$ applied to paint shop and general assembly WIP queues.

---

## 7. Quantitative Calculations & Engineering Trade-Offs

```text
Current Working Capital Metrics:
- Total Annualized Cost of Goods Sold (COGS) = Rs. 5,240 Crore.
- Daily COGS = Rs. 5,240 Cr / 365 = Rs. 14.356 Crore / day.
- Current Inventory Holdings = Rs. 920 Crore.
- Baseline DIO = Rs. 920 Cr / Rs. 14.356 Cr/day = 64.08 Days.

Target State:
- Target DIO = 38.0 Days.
- Target Inventory Holdings = 38.0 x Rs. 14.356 Cr = Rs. 545.5 Crore.
- Required Inventory Reduction = Rs. 920 Cr - Rs. 545.5 Cr = Rs. 374.5 Crore! (Exceeds Rs. 350 Cr target!).
- Annual Interest Expense Savings (at 12.5% WACC) = Rs. 374.5 Cr x 0.125 = Rs. 46.81 Crore/year!

Component Inventory Extraction Breakdown:
1. Battery Cell Pipeline Overhaul (Current: Rs. 380 Cr -> Target: Rs. 210 Cr = -Rs. 170 Cr):
   - Current: 55 days of cell buffer stock held to hedge against port customs and ocean delays.
   - Action: Negotiate bonded warehouse storage at Chennai Port with cell suppliers (LG Chem / CATL). Ola takes title only when containers exit port gates to Futurefactory.
   - Buffer reduced from 55 days to 20 days. Cash liberated: Rs. 170 Crore.

2. Domestic Mechanical & Plastics VMI Transition (Current: Rs. 260 Cr -> Target: Rs. 180 Cr = -Rs. 80 Cr):
   - Action: Transition 45 local Tier-1 vendors (chassis stampings, tires, mirrors, wiring) to Vendor-Managed Inventory (VMI) within an industrial park adjacent to Futurefactory.
   - Payment triggered strictly upon bar-code scan at Line Feed. Cash liberated: Rs. 80 Crore.

3. WIP Queue Reduction via Heijunka (Current: Rs. 90 Cr -> Target: Rs. 50 Cr = -Rs. 40 Cr):
   - Paint shop WIP buffer cut from 3,500 frames to 1,000 frames using level scheduling.
   - Little's Law: WIP cycle time drops from 48 hours to 14 hours. Cash liberated: Rs. 40 Crore.

4. Finished Goods Pull System (Current: Rs. 190 Cr -> Target: Rs. 105.5 Cr = -Rs. 84.5 Cr):
   - Transition from speculative dispatch to 100% customer-order pegged delivery.
   - Reduce regional depot stock from 14 days of forward cover to 6 days. Cash liberated: Rs. 84.5 Crore.

TOTAL LIQUIDITY UNLOCKED = Rs. 170 Cr + 80 Cr + 40 Cr + 84.5 Cr = Rs. 374.5 Crore!
```

---

## 8. Recommended Solution & Tactical Interventions
1. **Establish Chennai Port Bonded Consignment Depot:** Maintain title of incoming cell shipments with suppliers until physical dispatch to Krishnagiri.
2. **Execute Vendor-Managed Inventory (VMI) Contracts:** Switch top 45 domestic component vendors to on-site JIT consignment.
3. **Pull-Based Production Dispatch:** Lock vehicle paint and final assembly scheduling to confirmed retail financing approval triggers.

---

## 9. Implementation Roadmap (Phased Execution)
- **Month 1 (Days 1-30):** Sign bonded warehouse agreements with ocean shipping carriers and cell suppliers; establish EDI data link.
- **Month 2 (Days 31-60):** Renegotiate supplier terms for top 45 domestic vendors to VMI consignment billing; roll out Kanban bins.
- **Month 3 (Days 61-90):** Deploy ERP pull-system matching factory output to live regional delivery demand; draw down regional yard stockpiles.

---

## 10. Risks, Unintended Consequences & KPIs
- **Risks:** 
  1. Port strike or customs audit halting cell dispatches under lean 20-day buffer (Mitigate with multi-port routing via Ennore and Tuticorin).
  2. Supplier pushback against VMI terms (Mitigate with early payment financing discounts via Ola Treasury platform).
- **Key Performance Indicators (KPIs):**
  - Days of Inventory Outstanding (Target: <= 38 Days).
  - Absolute Working Capital Cash Liberated (Target: >= Rs. 350 Crore).
  - Production Line Stockout Incidents (Target: 0 incidents).

---

## 11. Executive-Level Presentation & Leadership Memo

```text
EXECUTIVE MEMO: TREASURY & SUPPLY CHAIN OPERATIONS
TO: Bhavish Aggarwal, Founder & CEO
DATE: November 20, 2026
SUBJECT: Rs. 375 Crore Working Capital Extraction Plan via DIO Compression

EXECUTIVE SUMMARY:
We have formulated an end-to-end inventory rationalization program that compresses Days of Inventory Outstanding (DIO) from 64 days to 38 days within 90 days. This liberates Rs. 374.5 Crore in non-dilutive liquidity and yields Rs. 46.8 Crore in permanent annual interest savings.

WHERE CASH WAS TRAPPED & HOW WE EXTRACT IT:
1. Battery Cells (Rs. 170 Cr unlocked): Moved from 55-day factory stockpile to a 20-day supplier-owned bonded warehouse at Chennai port.
2. Domestic VMI (Rs. 80 Cr unlocked): Top 45 local suppliers convert to Vendor-Managed Inventory; payment triggered only on line consumption.
3. Finished Goods (Rs. 84.5 Cr unlocked): Slashed regional yard inventory from 14 days to 6 days via direct customer order matching.
4. WIP De-cluttering (Rs. 40 Cr unlocked): Little's Law optimization of paint and assembly buffers.

RISK GOVERNANCE:
- Production continuity protected by dynamic lead-time safety stock algorithms ensuring 99.5% service level.
- Cash Extraction Milestone: Rs. 120 Cr in Month 1; Rs. 160 Cr in Month 2; Rs. 94.5 Cr in Month 3.
```
