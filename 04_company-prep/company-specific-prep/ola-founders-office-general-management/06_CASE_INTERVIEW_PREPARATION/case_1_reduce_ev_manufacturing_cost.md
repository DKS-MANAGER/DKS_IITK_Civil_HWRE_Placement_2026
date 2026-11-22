# Case 1: Reduce EV Manufacturing BOM Cost (Target: Rs. 12,000 / Scooter)

> **Scenario Label:** `[HYPOTHETICAL CASE - SYNTHETIC DATA]`  
> **Mandate:** Lead a cross-functional taskforce from the Founder's Office to extract Rs. 12,000 from the S1 Pro vehicle BOM without compromising AIS-156 safety compliance or real-world performance.

---

## 1. Problem Statement
With the reduction of government subsidies under the PM E-DRIVE scheme to Rs. 10,000 per scooter, Ola Electric faces an immediate margin compression of ~Rs. 15,000 per unit if consumer retail prices remain fixed. The Founder has mandated an aggressive **Rs. 12,000 BOM cost reduction per vehicle** on the Gen-2 S1 platform within 180 days, while strictly maintaining IDC range (195 km), TrueRange (150+ km), top speed (120 km/h), and structural crash safety (AIS-156 Amendment III compliance).

---

## 2. Clarifying Questions & Boundary Conditions
1. *What is the baseline BOM cost?* -> Baseline BOM is Rs. 98,000 for the S1 Pro (4 kWh pack).
2. *Are tooling and capital expenditure investments allowed?* -> Yes, up to Rs. 40 Crore capex is authorized provided payback is achieved within 9 months.
3. *Can cell chemistry or cell energy density be compromised?* -> No, NMC chemistry is locked for thermal safety validation; however, pack packaging architecture, busbars, and structural enclosures can be completely overhauled.
4. *Can software features be unbundled?* -> Yes, premium software features can be monetized via MoveOS software upgrades rather than embedded high-cost hardware sensors.

---

## 3. MECE Issue Tree

```text
                               TOTAL VEHICLE BOM REDUCTION (Target: Rs. 12,000)
                                                    |
         +------------------------------------------+------------------------------------------+
         |                                                                                     |
1. POWERTRAIN & BATTERY PACK (Rs. 6,500)                                       2. STRUCTURAL, ELECTRICAL & BODY (Rs. 5,500)
         |                                                                                     |
   +-----+-----+                                                                 +-------------+-------------+
   |           |                                                                 |                           |
CELL PACKAGING CELL-TO-PACK (CTP)                                           FRAME & CHASSIS            ELECTRONICS & HARNESS
- Eliminate module plastics (Rs. 2,800)                                     - Single-piece rear HPDC   - Consolidate 3 ECUs
- Conformal laser-welded busbars (Rs. 1,500)                                 die casting (Rs. 2,200)     into 1 domain MCU (Rs. 1,800)
- Structural thermal adhesive (Rs. 2,200)                                   - Standardize fasteners    - Optimize harness routing
                                                                              & brackets (Rs. 500)       & copper weight (Rs. 1,000)
```

---

## 4. Hypotheses
- **H1:** The existing multi-module battery enclosure introduces redundant structural aluminum and plastic walls that can be eliminated via monolithic Cell-to-Pack (CTP) integration.
- **H2:** The tubular steel trellis rear subframe requires 22 manual/robotic weld joints and 14 separate stampings that can be consolidated into a single High-Pressure Die Casting (HPDC).
- **H3:** Distributed Electronic Control Units (ECUs) across Body Control, Telematics, and BMS create excess wiring harnesses, connectors, and PCB silicon overhead.

---

## 5. Required Data & Telemetry Sources
1. **Component-level Costed BOM (c-BOM):** Teardown cost data for all 1,420 unique part numbers across mechanical, electrical, thermal, and software domains.
2. **Manufacturing Cycle Times & Scrap Rates:** First-Pass Yield (FPY) by assembly station at Futurefactory.
3. **Supplier Cost Breakdowns:** Raw material weight (Aluminium A380, Copper, PA66 polymer), conversion margins, and logistics landed costs.
4. **CAE Structural Simulation Data:** Torsional rigidity and stress strain tensors under AIS-156 drop impact.

---

## 6. Analysis Methodology
1. **Teardown & Value Analysis / Value Engineering (VAVE):** Benchmark S1 Pro against leading global 2W EV architectures (Gogoro, Ather, BMW CE 04).
2. **First-Principles Material Cost Modeling:** Calculate minimum thermodynamic/structural material requirements vs. current actual component weights.
3. **Tooling Capex vs. Unit Savings Trade-Off:** Discounted Cash Flow and payback analysis for high-pressure die casting tooling amortized over 20,000 units/month.

---

## 7. Quantitative Calculations & Engineering Trade-Offs

```text
Cost Optimization Accounting:
Baseline BOM: Rs. 98,000 | Target BOM: Rs. 86,000 | Required Reduction: Rs. 12,000

1. Monolithic Cell-to-Pack (CTP) Integration:
   - Old Design: 4 sub-modules with individual PA66 plastic shells, internal busbar harnesses, and retention brackets. Cost = Rs. 4,200.
   - New Design: Monolithic pack with direct cell adhesive potting and laser-welded copper-aluminum busbar plates. Cost = Rs. 1,400.
   - Net BOM Savings: Rs. 2,800 / scooter.

2. Frame Consolidation (High Pressure Die Casting):
   - Old Design: 14 stamped steel tubes welded with 22 robotic welding joints. Cost = Rs. 6,800.
   - New Design: Single high-pressure aluminum die-cast rear frame sub-assembly. Cost = Rs. 4,600.
   - Net BOM Savings: Rs. 2,200 / scooter.
   - Tooling Capex: Rs. 18 Crore for 2 HPDC moulds.
   - Payback Analysis at 20,000 units/month:
     Monthly Savings = 20,000 x Rs. 2,200 = Rs. 4.40 Crore.
     Payback Period = Rs. 18 Cr / Rs. 4.40 Cr = 4.09 Months (< 9-month threshold!).

3. Centralized Electronic Domain Controller:
   - Replace separate Body Control Module (BCM), BMS telemetry module, and Instrument Cluster processor with a single unified NXP/Qualcomm system-on-chip board.
   - Net BOM Savings: Rs. 1,800 / scooter.

4. Busbar & Thermal Interface Material (TIM) Optimization:
   - Replace manual silicone pad placement with automated 2-part polyurethane dispensing.
   - Net BOM Savings: Rs. 1,500 / scooter.

5. Harness Routing & Hardware SKU Rationalization:
   - Shorten wire harness length by 1.8 meters; reduce fastener SKUs from 42 to 14.
   - Net BOM Savings: Rs. 1,500 / scooter.

6. Direct Sourcing & SCM Renegotiation:
   - Direct Tier-2 sourcing of alloy wheels, disc brakes, and tubeless tires.
   - Net BOM Savings: Rs. 2,200 / scooter.

TOTAL IDENTIFIED BOM REDUCTION = Rs. 2,800 + 2,200 + 1,800 + 1,500 + 1,500 + 2,200 = Rs. 12,000 / scooter!
```

---

## 8. Recommended Solution & Tactical Interventions
1. **Approve HPDC Rear Frame Tooling:** Immediate purchase orders for two 2,500-ton HPDC dies.
2. **Deploy Monolithic CTP Architecture:** Eliminate intermediate battery modules, increasing volumetric packaging efficiency from 65% to 78%.
3. **Hardware-Software Domain Unification:** Consolidate wiring harnesses and integrate compute controllers.
4. **Standardize Fasteners:** Enforce a single M6/M8 hex flange bolt standard across 80% of structural fastenings.

---

## 9. Implementation Roadmap (Phased Execution)
- **Phase 1 (Days 1â€"45):** CAD/FEA simulation sign-off, tool vendor selection, release of Rs. 18 Cr tooling advance.
- **Phase 2 (Days 46â€"90):** First T1 samples of HPDC frame and CTP pack casing; run AIS-156 crash and environmental tests.
- **Phase 3 (Days 91â€"135):** Line modification at Futurefactory Station 8â€"14; pilot assembly run of 500 units; cycle time validation.
- **Phase 4 (Days 136â€"180):** 100% series production changeover; sunsetting of multi-piece stamped steel tooling.

---

## 10. Risks, Unintended Consequences & KPIs
- **Risks:** 
  1. Die-casting tool delivery delays from overseas mould-makers (Mitigate with penalty/bonus clause for delivery within 60 days).
  2. Gas porosity in aluminum casting leading to fatigue cracking (Mitigate with real-time vacuum assist and in-line X-ray computed tomography).
- **Key Performance Indicators (KPIs):**
  - Net BOM Cost per Scooter (Target: <= Rs. 86,000).
  - First-Pass Yield at Pack Assembly (Target: >= 98.5%).
  - Realized Tooling Capex Payback (Target: < 4.5 months).

---

## 11. Executive-Level Presentation & Leadership Memo

```text
EXECUTIVE MEMO: FOUNDER'S OFFICE TASKFORCE
TO: Bhavish Aggarwal, Founder & CEO
DATE: November 20, 2026
SUBJECT: Gen-2 S1 BOM Cost Reduction Program (Rs. 12,000/Unit Target Achievement)

EXECUTIVE SUMMARY:
We have identified and engineered Rs. 12,000 in sustainable, auditable BOM cost reductions across the Gen-2 S1 Pro platform, offsetting the PM E-DRIVE subsidy tapering and expanding vehicle gross margins from 22.5% to 32.3%.

KEY LEVERS:
1. Cell-to-Pack (CTP) Architecture: -Rs. 2,800/unit (elimination of module plastic shells and internal sub-harnesses).
2. HPDC Monolithic Rear Frame: -Rs. 2,200/unit (replaces 14 stamped steel tubes and 22 weld joints with 1 aluminum casting).
3. Centralized Domain Controller: -Rs. 1,800/unit (merges BCM and Telematics onto one silicon board).
4. Thermal Interface Material & Wiring: -Rs. 3,000/unit (automated gap-filler and harness shortening).
5. Sourcing & Fastener Rationalization: -Rs. 2,200/unit.

CAPITAL REQUIREMENT & RETURN:
- Required Capex: Rs. 18.0 Crore for die-casting moulds.
- Monthly Cash Savings at 20,000 Units: Rs. 24.0 Crore EBITDA uplift.
- Cash Payback Period: 4.1 Months.
- Safety & Performance Impact: Zero degradation in TrueRange or AIS-156 safety margins; torsional stiffness improved by +14%.

DECISION REQUIRED: Formal sign-off on Rs. 18 Cr HPDC tooling procurement by end of week.
```
