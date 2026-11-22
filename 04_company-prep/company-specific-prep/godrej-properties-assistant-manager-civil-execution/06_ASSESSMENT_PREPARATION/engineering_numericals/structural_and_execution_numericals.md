# Engineering Numerical Problem Bank
## 30 Fully Worked Step-by-Step Civil Engineering & Site Calculations

> **Scope:** 30 comprehensive, formula-driven numerical problems covering Concrete Mix Design, RCC Slabs, Beams, Columns, Foundations, Formwork Pressures, CPM Float, EVM Metrics, and Billing Deductions.

Total Problems: 30
---

### Problem 1. Target Mean Strength Calculation (IS 10262:2019)
**Difficulty:** Moderate
**Applicable Standard / Formula:** $f_m = f_{ck} + 1.65\sigma$
**Problem Statement:**
Calculate the target mean compressive strength ($f_m$) for M35 grade concrete with a standard deviation ($\sigma$) of $5.0\text{ MPa}$.

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
$$f_m = 35 + 1.65(5.0) = 35 + 8.25 = 43.25\text{ MPa}$$

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Determines the laboratory trial mix target before approving ready-mixed concrete (RMC) for structural columns.

---
---

### Problem 2. Dry Volume Material Multiplier for Concrete
**Difficulty:** Easy
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
Explain why a multiplier of $1.54$ is applied when calculating dry quantities of cement, sand, and aggregate for wet concrete volume.

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
Fresh wet concrete consists of packed solids with voids filled by water. In dry state, loose aggregates contain ~30-35% air voids, and sand contains ~20% voids.
  $$\text{Total Dry Volume} \approx 1.0\text{ (solid)} + 0.34\text{ (aggregate voids)} + 0.20\text{ (sand voids)} = 1.54\text{ to } 1.57\text{ times wet volume}$$

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Standard factor used in BOQ rate analysis and site material indenting.

---
---

### Problem 3. Cement & Aggregate Quantities for 1 cu.m of M20 (1:1.5:3) Concrete
**Difficulty:** Moderate
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
Calculate the weight of cement (in 50kg bags), volume of sand, and volume of aggregate for $1\text{ m}^3$ of nominal mix M20 (1:1.5:3) concrete.

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
- Dry Volume = $1\text{ m}^3 \times 1.54 = 1.54\text{ m}^3$
  - Sum of proportions = $1 + 1.5 + 3 = 5.5$
  - Cement Volume = $\frac{1}{5.5} \times 1.54 = 0.28\text{ m}^3$
  - Cement Weight = $0.28\text{ m}^3 \times 1440\text{ kg/m}^3 = 403.2\text{ kg} = \frac{403.2}{50} = 8.06\text{ bags} \approx 8.1\text{ bags}$
  - Sand Volume = $1.5 \times 0.28 = 0.42\text{ m}^3$ ($= 0.42 \times 35.315 = 14.83\text{ cft}$)
  - Coarse Aggregate Volume = $3 \times 0.28 = 0.84\text{ m}^3$ ($= 29.66\text{ cft}$)

---

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 4. Free Water-Cement Ratio and Net Water Content
**Difficulty:** Moderate
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
An RMC mix uses $380\text{ kg/m}^3$ of cementitious material and free $w/c = 0.40$. Fine aggregate contains $3.0\%$ surface moisture, and coarse aggregate is dry with $1.0\%$ absorption. Fine aggregate = $700\text{ kg}$, Coarse aggregate = $1150\text{ kg}$. Calculate net batching water to add at the plant.

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
- Design free water = $380 \times 0.40 = 152.0\text{ liters}$
  - Moisture contributed by sand = $700 \times 0.03 = +21.0\text{ liters}$
  - Moisture absorbed by stone = $1150 \times 0.01 = -11.5\text{ liters}$
  - Net aggregate contribution = $21.0 - 11.5 = +9.5\text{ liters}$

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 5. Cement Bags Required for 100 sq.m of 12mm Plaster (1:4 Mix)
**Difficulty:** Easy
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
Calculate cement bags and sand volume for $100\text{ m}^2$ of 12mm thick internal plaster (1:4 mix), assuming 20% extra for joint raking/wastage and 33% dry volume increase.

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
- Wet volume = $100 \times 0.012 = 1.20\text{ m}^3$
  - Add 20% for joints = $1.20 \times 1.20 = 1.44\text{ m}^3$
  - Dry volume ($+33\%$) = $1.44 \times 1.33 = 1.915\text{ m}^3$
  - Sum of proportions = $1 + 4 = 5$
  - Cement volume = $\frac{1}{5} \times 1.915 = 0.383\text{ m}^3$
  - Cement weight = $0.383 \times 1440 = 551.5\text{ kg} = 11.03\text{ bags} \approx 11\text{ bags}$
  - Sand volume = $4 \times 0.383 = 1.53\text{ m}^3$ ($54.1\text{ cft}$)

---

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 6. Aggregate Combined Flakiness and Elongation Index
**Difficulty:** Easy
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
A 10 kg sample of coarse aggregate has 1.2 kg flaky particles and 1.5 kg elongated particles (from non-flaky fraction). Calculate combined index.

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
$$\text{Combined Index} = \frac{1.2 + 1.5}{10.0} \times 100 = 27.0\%$$
  Since $27.0\% \le 35\%$, the aggregate is **ACCEPTED** per IS 383:2016.

---

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 7. Limiting Depth of Neutral Axis ($x_{u,\max}$)
**Difficulty:** Hard
**Applicable Standard / Formula:** $\frac{x_{u,\max}}{d} = \frac{0.0035}{0.0055 + 0.87 f_y / E_s}$
**Problem Statement:**
Calculate $x_{u,\max}$ for an effective depth $d = 500\text{ mm}$ for Fe 415, Fe 500, and Fe 550 steel per IS 456.

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
Refer to detailed mathematical steps below.

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 8. Moment of Resistance of Singly Reinforced Beam
**Difficulty:** Hard
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
Beam $b = 300\text{ mm}$, $d = 500\text{ mm}$, concrete M25 ($f_{ck}=25$), steel Fe 500 ($f_y=500$), provided with 4 bars of 20mm dia ($A_{st} = 1256\text{ mm}^2$). Calculate factored moment capacity ($M_u$).

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
1. Depth of actual neutral axis:
     $$x_u = \frac{0.87 f_y A_{st}}{0.36 f_{ck} b} = \frac{0.87 \times 500 \times 1256}{0.36 \times 25 \times 300} = \frac{546360}{2700} = 202.35\text{ mm}$$
  2. Limiting neutral axis: $x_{u,\max} = 0.46 \times 500 = 230\text{ mm}$.
  3. Since $x_u < x_{u,\max}$, section is **under-reinforced**.
  4. Moment of Resistance:
     $$M_u = 0.87 f_y A_{st} d \left(1 - \frac{A_{st} f_y}{b d f_{ck}}\right) = 546360 \times 500 \left(1 - \frac{1256 \times 500}{300 \times 500 \times 25}\right)$$
     $$M_u = 273.18 \times 10^6 \times (1 - 0.1675) = 227.42 \times 10^6\text{ N-mm} = 227.42\text{ kN-m}$$

---

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 9. Nominal Shear Stress & Stirrup Spacing
**Difficulty:** Hard
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
Beam $b = 300\text{ mm}$, $d = 500\text{ mm}$, subjected to factored shear force $V_u = 150\text{ kN}$. Concrete grade M25. Permissible concrete shear stress $\tau_c = 0.50\text{ MPa}$. Using 2-legged 8mm stirrups (Fe 500, $A_{sv} = 100.5\text{ mm}^2$), calculate spacing.

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
1. Nominal shear stress:
     $$\tau_v = \frac{V_u}{b d} = \frac{150 \times 10^3}{300 \times 500} = 1.00\text{ MPa} \quad (\tau_v < \tau_{c,\max} = 3.1\text{ MPa, OK})$$
  2. Shear carried by concrete: $V_{uc} = \tau_c b d = 0.50 \times 300 \times 500 = 75\text{ kN}$.
  3. Shear carried by steel: $V_{us} = V_u - V_{uc} = 150 - 75 = 75\text{ kN}$.
  4. Stirrup Spacing ($s_v$):
     $$s_v = \frac{0.87 f_y A_{sv} d}{V_{us}} = \frac{0.87 \times 500 \times 100.5 \times 500}{75 \times 10^3} = 291.4\text{ mm}$$
  5. Maximum permissible spacing per IS 456 cl 26.5.1.5:
     - $0.75 d = 0.75 \times 500 = 375\text{ mm}$
     - $300\text{ mm}$
     - Minimum shear steel spacing: $s_v \le \frac{0.87 f_y A_{sv}}{0.4 b} = \frac{0.87 \times 500 \times 100.5}{0.4 \times 300} = 364\text{ mm}$
  6. **Design Spacing:** Provide 2-legged 8mm stirrups at **250 mm c/c** (or 100mm c/c in seismic zones).

---

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 10. Development Length ($L_d$) Calculation (IS 456 cl 26.2.1)
**Difficulty:** Moderate
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
Calculate the tension development length ($L_d$) for a 20mm diameter Fe 500D bar embedded in M30 concrete.

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
- Design bond stress for M30 plain bars (IS 456 Table): $\tau_{bd} = 1.5\text{ N/mm}^2$
  - For deformed bars (IS 1786), increase by 60%: $\tau_{bd} = 1.5 \times 1.6 = 2.40\text{ N/mm}^2$
  - Design stress in steel: $\sigma_s = 0.87 f_y = 0.87(500) = 435\text{ MPa}$
  $$L_d = \frac{\phi \sigma_s}{4 \tau_{bd}} = \frac{20 \times 435}{4 \times 2.40} = \frac{8700}{9.6} = 906.25\text{ mm} \approx 910\text{ mm} \quad (\approx 45.3 \phi)$$

---

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 11. Rebar Unit Weights Verification
**Difficulty:** Easy
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
Derive the theoretical weight formula $W = D^2 / 162.2\text{ kg/m}$ and calculate weight of 12m length of 16mm rebar.

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
$$\text{Weight per meter} = \text{Area} \times \text{Length} \times \text{Density} = \frac{\pi D^2}{4 \times 10^6} \times 1.0 \times 7850 = \frac{D^2}{162.196} \text{ kg/m}$$
  For 16mm rebar: $w = \frac{16^2}{162.2} = 1.578\text{ kg/m}$. Total weight for 12m = $1.578 \times 12 = 18.94\text{ kg}$.

---

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 12. Bar Bending Schedule (BBS) Cutting Length
**Difficulty:** Easy
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
A simply supported beam has clear span $5000\text{ mm}$, bearing $300\text{ mm}$ on each side, cover $25\text{ mm}$. Bottom bar has 20mm diameter, anchored with 90-degree standard hooks at both ends (extension $= 12\phi$). Deduct for two 90-degree bends ($2 \times 2\phi$). Calculate cutting length.

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
- Total beam length = $5000 + 2(300) = 5600\text{ mm}$
  - Straight length between covers = $5600 - 2(25) = 5550\text{ mm}$
  - Hook addition at both ends = $2 \times 12\phi = 2 \times 12(20) = 480\text{ mm}$
  - Bend deduction = $2 \times (2\phi) = 4 \times 20 = 80\text{ mm}$

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 13. Column Short Axial Capacity (IS 456 cl 39.3)
**Difficulty:** Hard
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
Short tied column $400\text{ mm} \times 400\text{ mm}$, M30 concrete, 8 bars of 20mm dia (Fe 500, $A_{sc} = 2513\text{ mm}^2$). Calculate factored axial capacity ($P_u$).

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
- Gross area $A_g = 400 \times 400 = 160000\text{ mm}^2$
  - Net concrete area $A_c = 160000 - 2513 = 157487\text{ mm}^2$
  - Factored load formula:
    $$P_u = 0.40 f_{ck} A_c + 0.67 f_y A_{sc}$$
    $$P_u = 0.40(30)(157487) + 0.67(500)(2513) = 1889844 + 841855 = 2731699\text{ N} \approx 2731.7\text{ kN}$$

---

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 14. Minimum Eccentricity Check for Column
**Difficulty:** Moderate
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
Column $b = 300\text{ mm}$, $D = 500\text{ mm}$, unsupported length $L = 3600\text{ mm}$. Check minimum design eccentricity per IS 456 cl 25.4.

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
$$e_{\min, x} = \frac{L}{500} + \frac{D}{30} = \frac{3600}{500} + \frac{500}{30} = 7.2 + 16.67 = 23.87\text{ mm}$$
  Since $23.87 > 20.0\text{ mm}$, design for $e_{\min, x} = 23.87\text{ mm}$.
  $$e_{\min, y} = \frac{L}{500} + \frac{b}{30} = 7.2 + \frac{300}{30} = 7.2 + 10.0 = 17.2\text{ mm} \implies \text{Adopt } 20.0\text{ mm}$$

---

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 15. Lateral Pressure on Vertical Formwork
**Difficulty:** Moderate
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
Wall height $H = 3.6\text{ m}$, concrete density $25\text{ kN/m}^3$, placement rate $R = 2.0\text{ m/hr}$, temperature $25^\circ\text{C}$. Calculate maximum lateral formwork pressure ($P_{\max}$).

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
Refer to detailed mathematical steps below.

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 16. Beam Prop Load Calculation
**Difficulty:** Easy
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
Slab thickness $150\text{ mm}$, live construction load $2.0\text{ kN/m}^2$. Props spaced at $1.2\text{ m} \times 1.2\text{ m}$ grid. Calculate load per prop.

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
- Self-weight of concrete = $0.15 \times 25 = 3.75\text{ kN/m}^2$
  - Shuttering dead load = $0.40\text{ kN/m}^2$
  - Construction live load = $2.00\text{ kN/m}^2$
  - Total working load = $3.75 + 0.40 + 2.00 = 6.15\text{ kN/m}^2$
  - Tributary area per prop = $1.2 \times 1.2 = 1.44\text{ m}^2$

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 17. Formwork Stripping Strength Verification
**Difficulty:** Easy
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
M30 grade concrete slab must achieve at least $70\% f_{ck}$ before soffit props are removed. 7-day cube test results are: 22.5, 21.0, 23.5 MPa. Can props be removed?

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
- Required strength = $0.70 \times 30 = 21.0\text{ MPa}$.
  - Mean test strength = $\frac{22.5 + 21.0 + 23.5}{3} = 22.33\text{ MPa}$.
  - All individual results $\ge 21.0\text{ MPa}$.

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 18. Deflection Check for Slab Formwork Joists
**Difficulty:** Moderate
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
Timber joist spanning $1.2\text{ m}$ under uniform load $w = 5.0\text{ kN/m}$. $E = 10^4\text{ MPa}$, $I = 1.2 \times 10^7\text{ mm}^4$. Check if deflection is $\le L/360$.

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
$$\delta = \frac{5 w L^4}{384 E I} = \frac{5 \times 5.0 \times (1200)^4}{384 \times 10000 \times (1.2 \times 10^7)} = \frac{5.184 \times 10^{13}}{4.608 \times 10^{13}} = 1.125\text{ mm}$$
  Allowable deflection = $\frac{1200}{360} = 3.33\text{ mm}$.
  Since $1.125\text{ mm} \le 3.33\text{ mm}$, the timber joist is **ADEQUATE**.

---

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 19. Net Safe Bearing Capacity (SBC) from Terzaghi Formula
**Difficulty:** Hard
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
Strip footing $2.0\text{ m}$ wide at depth $1.5\text{ m}$ in soil with $\gamma = 18\text{ kN/m}^3$, $c = 10\text{ kN/m}^2$, $N_c = 14.8$, $N_q = 6.4$, $N_\gamma = 5.4$. Factor of safety $= 3.0$. Calculate net safe bearing capacity.

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
$$q_{nu} = c N_c + q (N_q - 1) + 0.5 \gamma B N_\gamma$$
  $$q = 1.5 \times 18 = 27\text{ kN/m}^2$$
  $$q_{nu} = 10(14.8) + 27(6.4 - 1) + 0.5(18)(2.0)(5.4) = 148 + 145.8 + 97.2 = 391.0\text{ kN/m}^2$$
  $$q_{ns} = \frac{q_{nu}}{\text{FOS}} = \frac{391.0}{3.0} = 130.33\text{ kN/m}^2$$

---

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 20. Pile Group Capacity Calculation
**Difficulty:** Hard
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
Group of 9 bored cast-in-situ piles ($3 \times 3$ grid), individual capacity $Q_u = 800\text{ kN}$, spacing $3D$. Using Converse-Labarre group efficiency formula, calculate group capacity.

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
- $m = 3$, $n = 3$, $D = 0.6\text{ m}$, $s = 1.8\text{ m}$, $\theta = \arctan(D/s) = \arctan(0.6/1.8) = 18.43^\circ$.
  $$\eta = 1 - \frac{\theta}{90} \left[\frac{(n-1)m + (m-1)n}{m n}\right] = 1 - \frac{18.43}{90} \left[\frac{2(3) + 2(3)}{9}\right] = 1 - 0.2048 \left(\frac{12}{9}\right) = 1 - 0.273 = 0.727$$
  $$\text{Group Capacity } Q_g = 9 \times 800 \times 0.727 = 5234.4\text{ kN}$$

---

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 21. Raft Foundation Contact Pressure
**Difficulty:** Easy
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
Building total dead + live load $= 80,000\text{ kN}$. Raft footprint is $25\text{ m} \times 20\text{ m}$. Foundation depth $= 4.0\text{ m}$ in soil with $\gamma = 18\text{ kN/m}^3$. Calculate gross and net contact pressure.

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
- Area $A = 25 \times 20 = 500\text{ m}^2$
  - Gross applied pressure $q_{gross} = \frac{80000}{500} = 160\text{ kN/m}^2$
  - Surcharge relief from excavated soil = $\gamma D_f = 18 \times 4.0 = 72\text{ kN/m}^2$
  - Net contact pressure $q_{net} = 160 - 72 = 88\text{ kN/m}^2$

---

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 22. Tremie Concrete Volume for Pile Borehole
**Difficulty:** Easy
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
Pile borehole diameter $800\text{ mm}$, depth $24\text{ m}$. Assume 15% overbreak factor. Calculate required concrete volume.

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
$$\text{Theoretical Volume} = \frac{\pi \times 0.8^2}{4} \times 24 = 0.50265 \times 24 = 12.06\text{ m}^3$$
  $$\text{With 15\% Overbreak} = 12.06 \times 1.15 = 13.87\text{ m}^3$$

---

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 23. CPM Float Calculation (Total Float & Free Float)
**Difficulty:** Moderate
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
Activity B has duration 6 days. Preceding activity finishes at day 4. Successor activity early start is day 15. Activity B late finish is day 18. Calculate ES, EF, LS, LF, Total Float (TF), and Free Float (FF).

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
- Early Start (ES) = 4; Early Finish (EF) = $4 + 6 = 10$.
  - Late Finish (LF) = 18; Late Start (LS) = $18 - 6 = 12$.

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 24. Critical Path Crashing Cost Slope
**Difficulty:** Hard
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
Activity A on critical path has normal duration 10 days at cost Rs. 50,000. It can be crashed to 7 days at cost Rs. 74,000. Calculate cost slope per day.

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
$$\text{Cost Slope} = \frac{\text{Crash Cost} - \text{Normal Cost}}{\text{Normal Duration} - \text{Crash Duration}} = \frac{74000 - 50000}{10 - 7} = \frac{24000}{3} = Rs. 8,000 \text{ per day}$$

---

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 25. Schedule Variance & SPI (Earned Value Management)
**Difficulty:** Moderate
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
At Day 60, Planned Value (PV) = Rs. 1.20 Cr, Earned Value (EV) = Rs. 1.05 Cr, Actual Cost (AC) = Rs. 1.15 Cr. Calculate Schedule Variance (SV), Cost Variance (CV), SPI, and CPI.

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
- $\text{SV} = \text{EV} - \text{PV} = 1.05 - 1.20 = -Rs. 0.15\text{ Cr}$ (Behind schedule)
  - $\text{CV} = \text{EV} - \text{AC} = 1.05 - 1.15 = -Rs. 0.10\text{ Cr}$ (Over budget)
  - $\text{SPI} = \frac{\text{EV}}{\text{PV}} = \frac{1.05}{1.20} = 0.875$
  - $\text{CPI} = \frac{\text{EV}}{\text{AC}} = \frac{1.05}{1.15} = 0.913$

---

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 26. Three-Point PERT Duration & Variance
**Difficulty:** Moderate
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
Activity has optimistic time $t_o = 4\text{ days}$, most likely $t_m = 7\text{ days}$, pessimistic $t_p = 16\text{ days}$. Calculate expected duration ($t_e$) and standard deviation ($\sigma$).

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
$$t_e = \frac{t_o + 4 t_m + t_p}{6} = \frac{4 + 4(7) + 16}{6} = \frac{48}{6} = 8.0\text{ days}$$
  $$\sigma = \frac{t_p - t_o}{6} = \frac{16 - 4}{6} = 2.0\text{ days} \implies \text{Variance } \sigma^2 = 4.0$$

---

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 27. Concrete Quantity Take-Off for Slab with Cutouts
**Difficulty:** Easy
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
Floor slab dimensions $20.0\text{ m} \times 12.0\text{ m} \times 0.15\text{ m}$. Contains two elevator cutouts of $2.2\text{ m} \times 2.0\text{ m}$ each. Calculate net concrete volume.

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
- Gross slab volume = $20.0 \times 12.0 \times 0.15 = 36.0\text{ m}^3$
  - Cutout deduction = $2 \times (2.2 \times 2.0 \times 0.15) = 2 \times 0.66 = 1.32\text{ m}^3$

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 28. Steel Reinforcement Estimation from Rule of Thumb
**Difficulty:** Easy
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
Residential high-rise building has total superstructure concrete volume of $2,500\text{ m}^3$. Using standard design benchmark of $110\text{ kg/m}^3$ of steel for residential frame, estimate steel tonnage and allowable 2.5% scrap wastage.

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
- Total steel weight = $2,500 \times 110 = 275,000\text{ kg} = 275.0\text{ Metric Tonnes (MT)}$
  - Scrap wastage at 2.5% = $275.0 \times 0.025 = 6.875\text{ MT}$

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 29. IS 1200 Plaster Opening Deduction Rules
**Difficulty:** Easy
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
Wall length $6.0\text{ m}$, height $3.0\text{ m}$ plastered on both sides. Contains one window opening $1.2\text{ m} \times 1.5\text{ m}$ ($1.8\text{ m}^2$). Calculate plaster deduction for both sides per IS 1200 Part 12.

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
- Opening area = $1.8\text{ m}^2$ (between 0.5 and 3.0 sq.m).
  - Gross area both faces = $2 \times (6.0 \times 3.0) = 36.0\text{ m}^2$.
  - Deduction = $1.8\text{ m}^2$ (deducted from one face only).

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

### Problem 30. Contractor Running Account (RA) Bill Net Payable
**Difficulty:** Moderate
**Applicable Standard / Formula:** Standard Indian Standard (IS 456 / IS 10262 / IS 1200) formulations.
**Problem Statement:**
Contractor submits RA Bill #5 for gross executed work of Rs. 40,00,000. Contract terms: Retention money = 5%, Mobilization advance recovery = 10%, TDS under Income Tax = 2%, TDS under GST = 2%, Work Contract Labor Cess = 1%. Calculate net payable amount.

**Key Assumptions & Units:** Standard SI engineering units (mm, m, N, kN, MPa, kg, MT). Nominal design parameters per relevant Indian Standard.
**Step-by-Step Worked Solution:**
- Gross Bill Amount = Rs. 40,00,000
  - Retention Money (5%) = Rs. 2,00,000
  - Mobilization Advance Recovery (10%) = Rs. 4,00,000
  - Subtotal after contract recoveries = Rs. 34,00,000
  - TDS (2% on gross) = Rs. 80,000
  - GST TDS (2% on gross) = Rs. 80,000
  - Labor Cess (1% on gross) = Rs. 40,00,000 \times 1% = Rs. 40,000
  - Total statutory tax deductions = Rs. 2,00,000

**Common Calculation Pitfalls:** Watch for unit inconsistencies (e.g. mixing N with kN or mm with m), omitting partial safety factors, or failing to stagger rebar laps.
**Practical Site Relevance:**
Direct field application during site supervision and inspection.
---

