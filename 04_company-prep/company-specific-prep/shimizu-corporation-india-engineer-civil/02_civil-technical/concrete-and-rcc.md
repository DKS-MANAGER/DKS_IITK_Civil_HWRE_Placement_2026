# Technical Guide: Concrete Technology & RCC Site Execution
## Mix Design, Batching, Placement, Curing, IS 456 Acceptance & Pour Cards

[![Module](https://img.shields.io/badge/Module-Concrete%20%26%20RCC-blue.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/02_civil-technical/concrete-and-rcc.md)
[![Standards](https://img.shields.io/badge/Standards-IS%20456%20%7C%20IS%2010262-orange.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/11_resources/indian-standards.md)
[![JD Link](https://img.shields.io/badge/JD%20Responsibility-2%20%26%203-green.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/01_company-and-role/jd-to-preparation-matrix.md)

---

## 1. Concrete Mix Design Principles (IS 10262:2019)

Concrete on Shimizu industrial sites is specified by characteristic compressive strength at 28 days ($f_{ck}$):
- **Lean Concrete (PCC):** M10 ($10$ N/mm²) or M15 for subgrade blinding layers.
- **Structural RCC:** M25, M30, M35 for isolated footings, rafts, columns, and grade slabs.
- **High-Performance Industrial Slabs & Machine Bases:** M40, M50 with steel fibers or silica fume.

```
+----------------------------------------------------------------------------------------------------+
|                                IS 10262:2019 MIX PROPORTIONING STEPS                               |
+----------------------------------------------------------------------------------------------------+
| 1. Target Mean Strength:    f'_ck = f_ck + 1.65 * s  (or f_ck + X, whichever is higher)            |
| 2. Water-Cement Ratio:      Selected from durability criteria (IS 456 Table 5) and strength curve  |
| 3. Water Content:           Based on nominal maximum aggregate size (20 mm) and slump target       |
| 4. Cementitious Material:   Calculation of cement + fly ash / GGBS content (min cement table 5)    |
| 5. Aggregate Proportions:   Volume fraction of coarse aggregate based on fine aggregate Zone       |
| 6. Trial Batches & Slump:   Laboratory trials, adjustment for chemical admixture dosage            |
+----------------------------------------------------------------------------------------------------+
```

### Durability Exposure Conditions (IS 456 Table 5)
- **Mild:** Sheltered from inclement weather (interior factory superstructures). Min cement: $300$ kg/m³, Max W/C: $0.55$, Min grade: M20.
- **Moderate:** Sheltered from rain, freezing, buried in ordinary soil. Min cement: $300$ kg/m³, Max W/C: $0.50$, Min grade: M25.
- **Severe:** Concrete surfaces exposed to severe rain, alternate wetting and drying, corrosive industrial soils. Min cement: $320$ kg/m³, Max W/C: $0.45$, Min grade: M30.

---

## 2. Fresh Concrete Inspection: Slump, Workability & Batching

### Slump Test (IS 1199:1959 / 2018)
- Test performed using standard Frustum Cone ($h = 300$ mm, bottom $\phi = 200$ mm, top $\phi = 100$ mm) filled in 4 equal layers, each tamped 25 times with a 16 mm bullet-nosed rod.
- **Specified Slumps on Site:**
  * Blinding concrete / PCC: $25-50$ mm.
  * Heavily reinforced footings and rafts: $100-125$ mm.
  * Pumped concrete: $125-150$ mm.
  * Tremie concrete (piles): $150-200$ mm.
- **Slump Loss & Site Rule:** Transit mixers in hot weather lose slump due to hydration. **Never allow site labor to add unmetered water to transit mixer drums to restore slump.** This spikes the W/C ratio and destroys compressive strength. Only approved chemical plasticizers / retarders under QA/QC supervision may be dosed.

---

## 3. Concrete Compressive Strength Acceptance Criteria (IS 456 Table 11)

### Cube Sampling Frequency
For each grade of concrete delivered per day:
- $1-5$ m³ concrete: 1 sample (minimum 3 test cubes for 28-day testing; additional 3 for 7-day).
- $6-15$ m³: 2 samples.
- $16-30$ m³: 3 samples.
- $31-50$ m³: 4 samples.
- Above $50$ m³: $4 + 1$ additional sample for each additional $50$ m³ or part thereof.

### Statistical Acceptance Rules (IS 456 Table 11)
A batch is legally accepted if both criteria are satisfied:
1. **Mean Strength Criterion:**
   $$\text{Mean of 4 consecutive non-overlapping test results} \ge f_{ck} + 0.825 \times \sigma \quad (\text{or } f_{ck} + 3 \text{ N/mm²})$$
   *(where standard deviation $\sigma$ is assumed as $4.0$ for M20/M25 and $5.0$ for M30-M50).*
2. **Individual Test Result Criterion:**
   $$\text{Any individual test result} \ge f_{ck} - 3 \text{ N/mm²}$$

---

## 4. Reinforcement Rules: Development Length, Lap Lengths & Cover

### Clear Concrete Cover (IS 456 Clause 26.4)
- Footings / Raft touching ground: **50 mm**.
- Columns: **40 mm** (or bar diameter, whichever is greater).
- Beams: **25 mm**.
- Slabs: **15-20 mm**.
- Liquid retaining structures / trenches: **40-50 mm**.

### Development Length ($L_d$) & Lap Lengths
The development length required to anchor tensile stress into concrete without pullout:
$$L_d = \frac{\phi \cdot \sigma_s}{4 \cdot \tau_{bd}} = \frac{\phi \cdot (0.87 f_y)}{4 \cdot \tau_{bd}}$$
*(where $\tau_{bd}$ is the design bond stress from IS 456 Clause 26.2.1.1, increased by 60% for Deformed HYSD bars).*

**Site Practical Rule:**
- Tension laps: Minimum $L_d$ or $30\phi$ (practically specified on Shimizu structural drawings as **$50\phi$** for Fe 500 rebar).
- Compression laps: Minimum $L_d$ or $24\phi$ (practically **$40\phi$**).
- **Staggering Rule:** Never lap more than 50% of tensile reinforcement at any single cross-section. Stagger lap joints by at least $1.3 L_d$ center-to-center.

---

## 5. Concrete Defects & Remediation Methodologies

| Defect | Root Cause | Prevention Strategy | Remediation Protocol |
|---|---|---|---|
| **Honeycombing** | Inadequate vibration, congested rebar, low slump, leaky formwork | Proper needle vibrator spacing ($1.5 \times$ radius of action), 50 mm cover blocks, form foam seals | Hack loose concrete to solid aggregate, clean with compressed air, apply epoxy bonding agent, pack with non-shrink structural microconcrete |
| **Cold Joints** | Delay between consecutive concrete lifts exceeding initial setting time | Match batching rate to pour rate; step-pour sequence; install retarders | Water-blast surface before final set to expose aggregate; for hardened cold joint, chip loose matrix, apply epoxy bonding bridge |
| **Plastic Shrinkage Cracking** | Rapid surface evaporation exceeding $1.0$ kg/m²/hr (hot, windy weather) | Wet burlap covers, aliphatic moisture barriers, fog misting | Apply low-viscosity epoxy injection resin for cracks $>0.2$ mm |
| **Segregation & Bleeding** | Free-fall drop $>1.5$ m, excessive water, over-vibration | Use tremie pipes or chutes; optimize sand grading Zone II | Re-vibrate concrete surface before initial set; absorb bleed water with clean vacuum pads |
