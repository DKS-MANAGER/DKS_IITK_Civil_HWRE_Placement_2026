# Technical Guide: 15 Fully Worked Civil Numerical Problems
## Step-by-Step Engineering Solutions for Written Assessments & Technical Interviews

[![Module](https://img.shields.io/badge/Module-Numerical%20Problems-blue.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/07_assessments/numerical-problems.md)
[![Calculations](https://img.shields.io/badge/Problems-15%20Worked%20Solutions-orange.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/07_assessments/mock-test-01.md)

---

## Numerical Problem 1: Concrete Mix Water & Cement Content (IS 10262)
**Problem Statement:** Design a standard concrete mix for M30 grade. The target mean strength is $38.25 \text{ N/mm²}$. Based on durability under severe exposure, maximum water-cement ratio is $0.45$. Nominal maximum aggregate size is 20 mm, and target slump is 125 mm. Water content for 50 mm slump is $186 \text{ L/m³}$. Superplasticizer reduces water demand by $20\%$. Calculate the required cement content.

**Solution:**
1. Slump adjustment: Increase water by 3% for every 25 mm slump above 50 mm.
   $$\text{Slump increase} = 125 - 50 = 75 \text{ mm} \implies 3 \times 3\% = +9\%$$
   $$\text{Adjusted water} = 186 \times 1.09 = 202.74 \text{ L/m³}$$
2. Admixture reduction: With 20% reduction:
   $$\text{Final water content } W = 202.74 \times (1 - 0.20) = \mathbf{162.2 \text{ L/m³}}$$
3. Cement content calculation:
   $$W/C = 0.45 \implies C = \frac{162.2}{0.45} = \mathbf{360.4 \text{ kg/m³}}$$
4. Check against IS 456 Table 5: Severe exposure minimum cement content is $320 \text{ kg/m³}$.
   $360.4 \text{ kg/m³} > 320 \text{ kg/m³}$ $\implies$ **O.K. Adopt 361 kg/m³.**

---

## Numerical Problem 2: Earthwork Prismoidal Volume Calculation
**Problem Statement:** An excavation pit for an underground retention basin has top dimensions $30.0 \times 20.0$ m at ground level (RL +100.00 m) and bottom dimensions $24.0 \times 14.0$ m at foundation level (RL +97.00 m). Calculate the excavation volume using the Prismoidal Formula.

**Solution:**
1. Depth of excavation $H = 100.00 - 97.00 = 3.0$ m.
2. Area of top surface $A_1 = 30.0 \times 20.0 = 600.0 \text{ m²}$.
3. Area of bottom surface $A_2 = 24.0 \times 14.0 = 336.0 \text{ m²}$.
4. Mid-section dimensions:
   $$L_m = \frac{30.0 + 24.0}{2} = 27.0 \text{ m}, \quad B_m = \frac{20.0 + 14.0}{2} = 17.0 \text{ m}$$
   $$\text{Area of mid-section } A_m = 27.0 \times 17.0 = 459.0 \text{ m²}$$
5. Prismoidal formula:
   $$V = \frac{H}{6} [A_1 + 4 A_m + A_2] = \frac{3.0}{6} [600.0 + 4(459.0) + 336.0]$$
   $$V = 0.5 \times [600.0 + 1836.0 + 336.0] = 0.5 \times 2772.0 = \mathbf{1,386.0 \text{ m³}}$$

---

## Numerical Problem 3: CPM Network & Float Analysis
**Problem Statement:** Consider a foundation package with activities:
- Activity A: Site Mobilization (Duration: 3 days, no predecessor)
- Activity B: Excavation (Duration: 5 days, Predecessor: A)
- Activity C: PCC Blinding (Duration: 2 days, Predecessor: B)
- Activity D: Rebar & Shuttering (Duration: 6 days, Predecessor: C)
- Activity E: Procurement of Anchor Bolts (Duration: 10 days, Predecessor: A)
- Activity F: Concrete Casting (Duration: 2 days, Predecessors: D, E)
Calculate project duration, critical path, and Total Float of Activity E.

**Solution:**
1. Forward Pass:
   - $ES_A = 0 \implies EF_A = 0 + 3 = 3$
   - $ES_B = 3 \implies EF_B = 3 + 5 = 8$
   - $ES_C = 8 \implies EF_C = 8 + 2 = 10$
   - $ES_D = 10 \implies EF_D = 10 + 6 = 16$
   - $ES_E = 3 \implies EF_E = 3 + 10 = 13$
   - $ES_F = \max(EF_D, EF_E) = \max(16, 13) = 16 \implies EF_F = 16 + 2 = \mathbf{18 \text{ days}}$
2. Project Duration = **18 days**.
3. Critical Path = **A -> B -> C -> D -> F** (Duration: $3 + 5 + 2 + 6 + 2 = 18$ days).
4. Backward Pass for Activity E:
   - $LF_F = 18 \implies LS_F = 18 - 2 = 16$
   - $LF_E = LS_F = 16 \implies LS_E = 16 - 10 = 6$
5. Total Float of Activity E:
   $$TF_E = LS_E - ES_E = 6 - 3 = \mathbf{3 \text{ days}}$$

---

## Numerical Problem 4: Bar Bending Schedule Cutting Length & Weight
**Problem Statement:** Calculate the cutting length and total weight of 100 column ties (rectangular stirrups) for a column of gross cross-section $600 \times 400$ mm. Stirrup diameter is 10 mm. Clear cover is 40 mm. Hook angle is $135^\circ$ with $10d$ extension.

**Solution:**
1. Core dimensions inside stirrup centerlines:
   $$A = 600 - 2(40) - 2(10/2) = 600 - 80 - 10 = 510 \text{ mm}$$
   $$B = 400 - 2(40) - 2(10/2) = 400 - 80 - 10 = 310 \text{ mm}$$
2. Perimeter = $2(510 + 310) = 2 \times 820 = 1640$ mm.
3. Two $135^\circ$ hooks: $2 \times 10d = 2 \times 100 = 200$ mm.
4. Total unbent length = $1640 + 200 = 1840$ mm.
5. Deductions for bends: Three $90^\circ$ bends ($3 \times 2d = 6d = 60$ mm) + Two $135^\circ$ bends ($2 \times 3d = 6d = 60$ mm) $\implies 120$ mm.
6. Cutting Length = $1840 - 120 = 1720$ mm = **1.720 m**.
7. Weight per stirrup: $w = (10^2 / 162.2) \times 1.72 = 0.6165 \times 1.72 = 1.060$ kg.
8. Total Weight for 100 stirrups = $100 \times 1.060 = \mathbf{106.0 \text{ kg} = 0.106 \text{ MT}}$.

---

## Numerical Problem 5: Machine Foundation Dynamic Frequency Check (IS 2974)
**Problem Statement:** A rotary compressor weighing $W_m = 60 \text{ kN}$ operates at $N = 1500 \text{ rpm}$ ($f = 25 \text{ Hz}$). It is mounted on a concrete foundation block of mass $M_f = 24,000 \text{ kg}$. The equivalent vertical soil spring stiffness is $K_z = 1.2 \times 10^8 \text{ N/m}$. Check if resonance is avoided.

**Solution:**
1. Machine mass: $M_m = 60,000 / 9.81 = 6,116$ kg.
2. Total vibrating mass: $M = M_f + M_m = 24,000 + 6,116 = 30,116$ kg.
3. Natural circular frequency:
   $$\omega_n = \sqrt{\frac{K_z}{M}} = \sqrt{\frac{1.2 \times 10^8}{30,116}} = \sqrt{3984.6} = 63.12 \text{ rad/s}$$
4. Natural frequency in Hz:
   $$f_n = \frac{\omega_n}{2\pi} = \frac{63.12}{6.283} = \mathbf{10.05 \text{ Hz}}$$
5. Frequency ratio:
   $$\frac{f_n}{f} = \frac{10.05}{25.0} = \mathbf{0.402}$$
6. Evaluation:
   Since $f_n / f = 0.402 < 0.50$, the foundation is **under-tuned** with a safety margin $>20\%$ from resonance. **Design is acceptable according to IS 2974.**

---

## Numerical Problem 6: Field Density Core Cutter Test Calculation
**Problem Statement:** In a core cutter test on compacted clay backfill:
- Internal diameter of cutter = 100 mm, Height = 130 mm.
- Mass of empty cutter = 1,020 g.
- Mass of cutter + wet soil = 3,010 g.
- Laboratory MDD = $1.82 \text{ g/cm³}$, OMC = $14.5\%$.
- Moisture content sample: Wet soil mass = 25.0 g, Dry soil mass after oven drying = 21.8 g.
Calculate dry density and check if 95% compaction is achieved.

**Solution:**
1. Volume of cutter $V_c = \pi \times (5.0)^2 \times 13.0 = 1021.0 \text{ cm³}$.
2. Mass of wet soil $W_s = 3010 - 1020 = 1990$ g.
3. Bulk density $\rho = 1990 / 1021.0 = 1.949 \text{ g/cm³}$.
4. Field moisture content $w$:
   $$w = \frac{25.0 - 21.8}{21.8} = \frac{3.2}{21.8} = 0.1468 = 14.68\%$$
5. Field dry density $\rho_d$:
   $$\rho_d = \frac{\rho}{1 + w} = \frac{1.949}{1 + 0.1468} = \frac{1.949}{1.1468} = \mathbf{1.699 \text{ g/cm³}}$$
6. Relative Compaction:
   $$\text{Compaction } (\%) = \left(\frac{1.699}{1.820}\right) \times 100 = \mathbf{93.35\%}$$
7. Check: $93.35\% < 95.0\%$. **FAILED. Compaction must be rejected. Reroll with 2 additional roller passes.**

---

## Numerical Problem 7: Rate Analysis for Plain Cement Concrete (PCC 1:4:8)
**Problem Statement:** Calculate the rate per 1.0 m³ of PCC (1 cement : 4 coarse sand : 8 stone aggregate 40 mm nominal size), given:
- Dry volume factor = 1.52 (i.e., 1.52 m³ dry materials yield 1.0 m³ wet concrete).
- Cement cost = ?350 / 50 kg bag (?7.0/kg); Sand = ?1,200/m³; Aggregate = ?1,300/m³.
- Labor & equipment per m³ = ?750.
- Water & electric charges = 1%; Contractor profit & overheads = 15%.

**Solution:**
1. Total parts of mix = $1 + 4 + 8 = 13$ parts.
2. Cement volume = $(1 / 13) \times 1.52 = 0.1169 \text{ m³}$.
   Cement mass = $0.1169 \times 1440 \text{ kg/m³} = 168.37$ kg = **3.37 bags**.
   Cement cost = $3.37 \times 350 = \text{?}1,179.50$.
3. Sand volume = $(4 / 13) \times 1.52 = 0.4677 \text{ m³}$.
   Sand cost = $0.4677 \times 1200 = \text{?}561.24$.
4. Aggregate volume = $(8 / 13) \times 1.52 = 0.9354 \text{ m³}$.
   Aggregate cost = $0.9354 \times 1300 = \text{?}1,216.02$.
5. Total Material Cost = $1179.50 + 561.24 + 1216.02 = \text{?}2,956.76$.
6. Prime Cost = Materials + Labor = $2956.76 + 750.00 = \text{?}3,706.76$.
7. Add 1% Water/Power = ?37.07. Subtotal = ?3,743.83.
8. Add 15% CP & OH = $0.15 \times 3743.83 = \text{?}561.57$.
9. **Total Rate per m³ (excluding GST)** = $3743.83 + 561.57 = \mathbf{?4,305.40}$.

---

## Numerical Problem 8: Anchor Bolt Tensile Capacity Check
**Problem Statement:** An equipment baseplate is anchored by 4 Grade 8.8 bolts of diameter $d = 24 \text{ mm}$. Ultimate tensile strength $f_{ub} = 800 \text{ N/mm²}$ and yield strength $f_{yb} = 640 \text{ N/mm²}$. The net tensile stress area $A_n = 353 \text{ mm²}$. Under overturning wind load, the maximum factored tensile pullout force on the bolt group is $180 \text{ kN}$. Check structural adequacy according to IS 800:2007.

**Solution:**
1. Tensile capacity of a single bolt (IS 800 Clause 10.3.5):
   $$T_{db} = \frac{T_{nb}}{\gamma_{mb}} = \frac{0.9 \times f_{ub} \times A_n}{\gamma_{mb}}$$
   Where partial safety factor $\gamma_{mb} = 1.25$.
   $$T_{db} = \frac{0.9 \times 800 \times 353}{1.25} = \frac{254,160}{1.25} = 203,328 \text{ N} = \mathbf{203.3 \text{ kN}}$$
2. Check against yield capacity:
   $$T_{db, \text{yield}} = \frac{A_g \times f_{yb}}{\gamma_{m0}} = \frac{452 \times 640}{1.10} = 263.0 \text{ kN}$$
   Design tensile strength per bolt = **203.3 kN**.
3. Force per bolt (assuming 2 bolts resist tension equally):
   $$T = \frac{180 \text{ kN}}{2} = \mathbf{90.0 \text{ kN}}$$
4. Evaluation:
   $$T / T_{db} = 90.0 / 203.3 = \mathbf{0.443} < 1.0 \implies \mathbf{O.K. Safe in tension.}$$

---

## Numerical Problem 9: Earned Value Project Cost & Schedule Forecasting
**Problem Statement:** Total project budget at completion $BAC = \text{?}20.0 \text{ Crores}$. At Month 6, planned progress was $50\%$ ($PV = \text{?}10.0 \text{ Cr}$). Actual physical progress achieved is $42\%$ ($EV = \text{?}8.4 \text{ Cr}$). Actual expenditure to date $AC = \text{?}9.1 \text{ Cr}$.
Calculate:
1. Schedule Performance Index (SPI) and Cost Performance Index (CPI).
2. Estimate at Completion (EAC) assuming current cost performance persists.

**Solution:**
1. $$SPI = \frac{EV}{PV} = \frac{8.4}{10.0} = \mathbf{0.84} \quad (\text{Behind schedule})$$
   $$CPI = \frac{EV}{AC} = \frac{8.4}{9.1} = \mathbf{0.923} \quad (\text{Over budget})$$
2. Estimate at Completion:
   $$EAC = \frac{BAC}{CPI} = \frac{20.0}{0.923} = \mathbf{?21.67 \text{ Crores}}$$
3. Projected Cost Overrun = $21.67 - 20.00 = \mathbf{?1.67 \text{ Crores}}$.

---

## Numerical Problem 10: Stormwater Pipe Drainage Capacity (Manning's Equation)
**Problem Statement:** An industrial plant site has a peak rainfall runoff discharge of $Q = 0.45 \text{ m³/s}$. An underground circular concrete stormwater pipe ($n = 0.013$) is laid at a longitudinal slope of $1 \text{ in } 500$ ($S = 0.002$). Calculate the required pipe diameter $D$ assuming the pipe runs full under gravity flow.

**Solution:**
1. Manning's equation for pipe running full:
   $$Q = \frac{1}{n} \cdot A \cdot R^{2/3} \cdot S^{1/2}$$
   Where $A = \frac{\pi D^2}{4}$, and Hydraulic Radius $R = \frac{D}{4}$.
   $$Q = \frac{1}{n} \left(\frac{\pi D^2}{4}\right) \left(\frac{D}{4}\right)^{2/3} S^{1/2} = \frac{\pi}{4 \times 4^{2/3}} \times \frac{1}{n} \times D^{8/3} \times S^{1/2} = 0.3117 \times \frac{1}{n} \times S^{1/2} \times D^{8/3}$$
2. Substituting values:
   $$0.45 = 0.3117 \times \frac{1}{0.013} \times (0.002)^{1/2} \times D^{8/3}$$
   $$0.45 = 0.3117 \times 76.923 \times 0.04472 \times D^{8/3} = 1.0722 \times D^{8/3}$$
3. Solving for $D$:
   $$D^{8/3} = \frac{0.45}{1.0722} = 0.4197 \implies D = (0.4197)^{3/8} = (0.4197)^{0.375} = \mathbf{0.723 \text{ m}} = \mathbf{723 \text{ mm}}$$
4. Select standard commercial pipe diameter: **800 mm NP3 RCC pipe.**

---

## Numerical Problem 11: Steel Reinforcement Scrap Reconciliation
**Problem Statement:** A warehouse foundation package has a theoretical BBS steel requirement of $450 \text{ MT}$. The store issued $465 \text{ MT}$ of steel. At the end of the package, $9.0 \text{ MT}$ of usable cut pieces ($>1.0$ m length) were returned to store, and $8.5 \text{ MT}$ of scrap $(<1.0$ m) was sold to scrap yard. Calculate scrap percentage and verify if it exceeds allowable contract limit of $2.5\%$.

**Solution:**
1. Net steel consumed = $\text{Total Issued} - \text{Usable Returned} = 465 - 9.0 = 456.0 \text{ MT}$.
2. Actual Scrap generated = $8.5 \text{ MT}$.
3. Scrap percentage relative to theoretical design:
   $$\text{Scrap } (\%) = \left(\frac{8.5}{450.0}\right) \times 100 = \mathbf{1.89\%}$$
4. Total loss percentage (including rolling margin and scrap):
   $$\text{Total Variance } (\%) = \left(\frac{456.0 - 450.0}{450.0}\right) \times 100 = \frac{6.0}{450.0} \times 100 = \mathbf{1.33\%}$$
5. Evaluation: Both scrap ($1.89\% \le 2.5\%$) and total variance ($1.33\% \le 2.5\%$) are within contract limits. **Acceptable.**

---

## Numerical Problem 12: Column Pedestal Baseplate Grout Volume
**Problem Statement:** A factory hall has 24 structural steel column pedestals. Each pedestal has a baseplate of dimensions $800 \times 800 \times 40$ mm, resting on four $150 \times 150 \times 400$ mm deep bolt pocket sleeves. The grout gap between top of concrete pedestal and bottom of baseplate is $50$ mm. Calculate the total volume of non-shrink grout required (including 10% wastage).

**Solution:**
1. Grout volume under baseplate per column:
   $$V_1 = 0.80 \times 0.80 \times 0.050 = 0.032 \text{ m³}$$
2. Grout volume inside 4 bolt pockets:
   $$V_2 = 4 \times (0.15 \times 0.15 \times 0.40) = 4 \times 0.009 = 0.036 \text{ m³}$$
3. Net grout per pedestal = $V_1 + V_2 = 0.032 + 0.036 = 0.068 \text{ m³}$.
4. Total net grout for 24 pedestals = $24 \times 0.068 = 1.632 \text{ m³}$.
5. Adding 10% allowance for spillage and pocket overbreak:
   $$\text{Total Grout} = 1.632 \times 1.10 = \mathbf{1.795 \text{ m³}} \approx \mathbf{1.80 \text{ m³}}$$

---

## Numerical Problem 13: Concrete Pump Productivity & Pour Duration
**Problem Statement:** A raft foundation requires pouring $420 \text{ m³}$ of M35 concrete. A stationary concrete pump with an effective field placing capacity of $35 \text{ m³/hr}$ is deployed, supplied by 6 transit mixers of $7 \text{ m³}$ capacity each. The round-trip turnaround time of each transit mixer (including washing, traffic, and discharge) is 70 minutes.
1. Determine whether the transit mixers can maintain continuous pump operation without pump starving.
2. Calculate total pour time.

**Solution:**
1. Continuous supply rate required by pump = $35 \text{ m³/hr}$.
2. Transit mixer fleet delivery capacity:
   - Each mixer delivers 7 m³ every 70 minutes ($1.167$ hours).
   - Delivery rate per mixer = $7 / 1.167 = 6.0 \text{ m³/hr}$.
   - Total delivery rate of 6 mixers = $6 \times 6.0 = \mathbf{36.0 \text{ m³/hr}}$.
3. Check: Delivery rate ($36.0 \text{ m³/hr}$) $>$ Pump capacity ($35.0 \text{ m³/hr}$). **Continuous pouring is assured.**
4. Total pour time = $420 \text{ m³} / 35 \text{ m³/hr} = \mathbf{12.0 \text{ hours}}$.
   Adding 1.0 hour for pipe line setup, priming, and cleanout = **13.0 hours total shift duration.**

---

## Numerical Problem 14: Liquidated Damages Financial Exposure
**Problem Statement:** A project contract value is ?15.0 Crores with a scheduled completion period of 12 months. The contract contains an LD clause of $0.5\%$ per week of unexcused delay, capped at $10\%$ of contract value. The contractor finishes the project 6 weeks late. The employer caused 2 weeks of delay (approved EOT), while 4 weeks were contractor defaults. Calculate the LD deduction.

**Solution:**
1. Total gross delay = 6 weeks.
2. Approved EOT = 2 weeks.
3. Net culpable contractor delay = $6 - 2 = \mathbf{4 \text{ weeks}}$.
4. Weekly LD rate = $0.5\% \text{ of } \text{?}15,00,00,000 = \text{?}7,50,000 \text{ per week}$.
5. Total LD deduction = $4 \text{ weeks} \times \text{?}7,50,000 = \mathbf{?30,00,000} \text{ (?30 Lakhs)}$.
6. Check against cap: Maximum allowable LD ($10\%$) = ?1.50 Crores.
   ?30 Lakhs $\le$ ?1.50 Crores $\implies$ **Deduction is ?30,00,000.**

---

## Numerical Problem 15: Subcontractor Running Account Bill Net Payable
**Problem Statement:** A civil subcontractor submits an RA bill with the following certified measurements:
- Item 1: Soil excavation = 2,500 m³ @ ?140/m³.
- Item 2: PCC M10 = 180 m³ @ ?4,200/m³.
- Item 3: RCC M30 Footings = 420 m³ @ ?6,800/m³.
- Item 4: Rebar cutting and tying = 45 MT @ ?8,500/MT.
Contractual deductions: Retention Money @ 5%, Mobilization Advance recovery @ 10% of gross bill, TDS @ 2%. Calculate the net payable amount to the subcontractor.

**Solution:**
1. Gross Bill Amount:
   - Excavation: $2500 \times 140 = \text{?}3,50,000$
   - PCC M10: $180 \times 4200 = \text{?}7,56,000$
   - RCC M30: $420 \times 6800 = \text{?}28,56,000$
   - Rebar: $45 \times 8500 = \text{?}3,82,500$
   - **Gross Total = ?43,44,500**
2. Deductions:
   - Retention Money ($5\%$): $0.05 \times 43,44,500 = \text{?}2,17,225$
   - Mobilization Advance ($10\%$): $0.10 \times 43,44,500 = \text{?}4,34,450$
   - TDS ($2\%$): $0.02 \times 43,44,500 = \text{?}86,890$
   - Total Deductions = $2,17,225 + 4,34,450 + 86,890 = \mathbf{?7,38,565}$
3. Net Payable Amount:
   $$\text{Net Payable} = 43,44,500 - 7,38,565 = \mathbf{?36,05,935}$$
