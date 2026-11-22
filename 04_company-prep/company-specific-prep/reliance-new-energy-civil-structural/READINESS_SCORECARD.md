# Placement Readiness Scorecard: Reliance New Energy Civil / Structural Engineer

> **Purpose:** Quantitative assessment tool to audit candidate readiness across the six core responsibilities `[JD]`.  
> **Evaluation Rule:** Do NOT mark a topic complete merely because notes were read. Completion requires verified problem-solving, equation derivation, or software workflow explanation.

---

## 1. Master Evaluation Scorecard

| Area # | Technical Domain | Weight | Target Benchmark | Self-Score (/10) | Verified Artifact / Deliverable | Status |
|---|---|---|---|---|---|---|
| **Area 1** | Tower Types, Geometry & Bracing | 15% | Identify suspension vs tension towers; calculate slenderness of angle leg. | `[ ] / 10` | Solved manual buckling problem for ISA $150 	imes 150 	imes 12$. | `PENDING` |
| **Area 2** | Sag-Tension & Clearances | 20% | Derive catenary sag; compute ruling span; check CEA Rule 58 clearances. | `[ ] / 10` | Worked out sag at $75^\circ	ext{C}$ and wind swing angle $	heta$. | `PENDING` |
| **Area 3** | Tower Loading & IS 802 | 20% | Calculate transverse wind load on conductors; broken-wire torsion on cross-arm. | `[ ] / 10` | Solved complete load tree for 400 kV D/C suspension tower. | `PENDING` |
| **Area 4** | Geotech & Foundation Uplift | 20% | Evaluate borehole log; compute pad-chimney uplift capacity via frustum of earth. | `[ ] / 10` | Full design calculation of pad footing with submerged water table. | `PENDING` |
| **Area 5** | Software Principles (PLS/STAAD) | 10% | Explain PLS-CADD spotting criteria; PLS-TOWER non-linear checks; STAAD reactions. | `[ ] / 10` | Articulated step-by-step reaction export and boundary conditions. | `PENDING` |
| **Area 6** | BOQ, BBS & Vendor Review | 10% | Prepare BBS for foundation chimney; audit sample vendor drawing with NCRs. | `[ ] / 10` | Completed BBS sheet with cutting lengths, hooks, and laps. | `PENDING` |
| **Area 7** | Candidate Research Defense | 5% | Bridge HWRE scour thesis to transmission tower foundation scour and fluid drag. | `[ ] / 10` | Rehearsed 2-minute defense of CFD/numerical modeling transfer. | `PENDING` |
| **TOTAL** | **Weighted Readiness** | **100%** | **Target: $\ge 85\%$ for High Placement Confidence** | `[ ] / 100` | **Pass Threshold: 75/100** | `PENDING` |

---

## 2. Qualitative Competency Gateways

Before attending the technical interview, candidate must pass these five qualitative gates:

- [ ] **Gate 1 (Formula Recall):** Can write without assistance:
  - Catenary sag equation: $S = rac{T_0}{w} \left(\coshrac{w L}{2 T_0} - 1ight) pprox rac{w L^2}{8 T_0}$.
  - Ruling span formula: $L_r = \sqrt{rac{\sum L_i^3}{\sum L_i}}$.
  - Wind force on conductor: $F_{wc} = P_d \cdot d \cdot L_{wind} \cdot C_d \cdot \sin^2	heta$.
  - Inverted frustum of earth uplift equation: $U = W_{conc} + W_{soil} = V_c \gamma_c + V_s \gamma_s$.
- [ ] **Gate 2 (Standard Limits Recall):**
  - CEA ground clearance: $400	ext{ kV} = 8.84	ext{ m}$; $765	ext{ kV} = 15.5	ext{ m}$ (Reg. 58).
  - IS 802 slenderness limits: Leg members $\lambda \le 120$; Bracing carrying calculated stress $\lambda \le 200$; Redundant members $\lambda \le 250$.
  - Factor of safety for tower foundations against uplift: $FS \ge 1.5$ (Normal), $FS \ge 1.2$ (Broken Wire).
- [ ] **Gate 3 (Software Workflow):**
  - Can explain how terrain ASCII/LiDAR data is imported into PLS-CADD to generate ground clearance profiles.
  - Can explain why PLS-TOWER uses angle non-linear beam/truss elements rather than standard 6-DOF frame elements in STAAD.Pro.
- [ ] **Gate 4 (Site & Vendor Savvy):**
  - Can review a mill test certificate (MTC) and identify yield strength ($f_y \ge 250	ext{ MPa}$ for E250, $\ge 350	ext{ MPa}$ for E350) and galvanization mass ($\ge 610	ext{ g/m}^2$, $pprox 86\ \mu	ext{m}$).
- [ ] **Gate 5 (HWRE Fit Defense):**
  - Can articulate how OpenFOAM / CFD Navier-Stokes solutions demonstrate rigorous computational mastery directly transferable to atmospheric boundary layer wind forces on lattice towers.
