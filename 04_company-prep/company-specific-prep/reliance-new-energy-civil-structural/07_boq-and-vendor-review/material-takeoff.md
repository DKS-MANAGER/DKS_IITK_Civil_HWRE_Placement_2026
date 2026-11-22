# Structural Material Takeoff (MTO): Rolling Margins, Bolt Schedules & Galvanization

> **Scope:** Detailed engineering Material Takeoff (MTO) schedules, steel rolling margin tolerances per IS 1852, bolt grip length sizing equations, and hot-dip galvanization mass calculations per IS 4759 and IS 12427 `[STANDARD]` `[OFFICIAL]`.

---

## 1. Engineering Fundamentals & Procurement Mechanics

Structural Material Takeoff (MTO) translates engineering structural models and shop drawings into procurement purchase orders:
1. **Net Calculated Weight ($W_{\text{net}}$):** The theoretical volume of each steel angle profile multiplied by nominal steel density ($\rho_s = 7850\text{ kg/m}^3$).
2. **Rolling Margin Allowances (IS 1852:1985):** Hot-rolled equal angles produced in commercial steel rolling mills have allowable sectional dimensional tolerances. Mill products frequently roll heavy (thickness $+2.5\%$ to $+3.5\%$ above nominal), meaning delivered tonnage exceeds theoretical drafting weight.
3. **Off-Cut Cutting Scrap ($e_{\text{scrap}}$):** Structural angles are manufactured in standard commercial mill lengths ($6.0\text{ m}, 9.0\text{ m}, 12.0\text{ m}$). Fabricating tower members ($2.2\text{ m}, 3.1\text{ m}, 4.7\text{ m}$) generates unavoidable remnant scraps ($3.0\% - 5.0\%$).
4. **Hot-Dip Galvanization Mass:** Transmission towers are galvanized to resist atmospheric corrosion, depositing zinc coating mass of $\ge 610\text{ g/m}^2$, which adds **$+4.0\% - 5.0\%$** to the raw black steel tonnage `[STANDARD]`.

---

## 2. Governing Equations

### 2.1 Commercial Procurement Steel Tonnage
$$W_{\text{procured}} = W_{\text{net}} \cdot (1 + e_{\text{rolling}} + e_{\text{scrap}})$$
- Rolling margin: $e_{\text{rolling}} \approx +0.025$ ($+2.5\%$)
- Fabrication scrap: $e_{\text{scrap}} \approx +0.035$ ($+3.5\%$)
- Procurement multiplier: $\approx \mathbf{1.060 \times W_{\text{net}}}$.

### 2.2 Structural Bolt Length Sizing Equation ($L_{\text{bolt}}$)
For a bolted joint clamping a total metal pack thickness $t_{\text{pack}}$ (sum of connected member flanges and gusset plates):
$$\mathbf{L_{\text{bolt}} = t_{\text{pack}} + t_{\text{washer}} + t_{\text{nut}} + l_{\text{protrusion}}}$$
where:
- $t_{\text{washer}}$: Hardened steel washer thickness ($3.5\text{ mm}$ to $4.0\text{ mm}$ per IS 6649 / IS 2016).
- $t_{\text{nut}}$: Heavy hex nut thickness ($\approx 0.8 \cdot d_{\text{bolt}}$).
- $l_{\text{protrusion}}$: Minimum bolt thread protrusion beyond nut face ($\ge 2$ to $3\text{ thread pitches} \approx 6.0\text{ mm} - 8.0\text{ mm}$).
- **Standard Sizing Rule:** Round up calculated $L_{\text{bolt}}$ to the nearest standard commercial $5\text{ mm}$ increment ($35, 40, 45, 50, 55, 60, 65\text{ mm}$).

### 2.3 Hot-Dip Zinc Coating Mass (IS 4759:1996)
- Minimum average zinc mass: $M_{\text{zinc}} \ge 610\text{ g/m}^2$ (equivalent to $\approx 86\text{ \mu m}$ thickness).
- For equal angle of leg width $B$ and thickness $t$, total perimeter exposed to galvanizing bath:
  $$P_{\text{surf}} \approx 2 \cdot (2 B) = 4 B \quad [\text{m/m}]$$
- Zinc mass per meter of angle:
  $$\mathbf{w_{\text{zinc}} = 4 \cdot B \cdot M_{\text{zinc}} \quad [\text{kg/m}]}$$

---

## 3. Fully Worked Structural Bolt & Steel Takeoff Numerical

### Problem Statement
A leg splice in a $400\text{ kV}$ Double-Circuit tower connects:
- Main lower leg angle: ISA 150x150x15 ($t_1 = 15.0\text{ mm}$)
- Outer splice angle: ISA 150x150x12 ($t_2 = 12.0\text{ mm}$)
- Inner splice plate: Flat $130 \times 12\text{ mm}$ ($t_3 = 12.0\text{ mm}$)
Fastener: M20 Grade 5.6 Galvanized Bolts ($d = 20\text{ mm}$, pitch $p = 2.5\text{ mm}$).  
Given: Washer thickness $t_w = 4.0\text{ mm}$, Nut thickness $t_n = 16.0\text{ mm}$, Minimum thread protrusion $l_p = 3 \times 2.5 = 7.5\text{ mm}$.

**Calculate:**
1. Clamped pack thickness $t_{\text{pack}}$.
2. Calculated bolt length and specified commercial bolt designation.
3. Total galvanized steel weight for 100 towers if net theoretical black steel is $1450.0\text{ MT}$.

---

### Detailed Solution:
1. **Total Clamped Pack Thickness:**
   $$t_{\text{pack}} = t_1 + t_2 + t_3 = 15.0 + 12.0 + 12.0 = \mathbf{39.0\text{ mm}}$$
2. **Calculated Bolt Length:**
   $$L_{\text{calc}} = t_{\text{pack}} + t_w + t_n + l_p = 39.0 + 4.0 + 16.0 + 7.5 = \mathbf{66.5\text{ mm}}$$
   - Round up to nearest standard $5\text{ mm}$ increment:
   - **Specified Bolt Length:** **$L_{\text{bolt}} = \mathbf{70\text{ mm}}$**.
   - **Official Designation:** **Bolt M20 x 70 Grade 5.6 Galvanized with Nut and Spring Washer**.
3. **Total Galvanized Steel Procurement Mass:**
   - Net theoretical black steel: $W_{\text{net}} = 1450.0\text{ MT}$.
   - Rolling margin ($+2.5\%$): $+36.25\text{ MT}$.
   - Off-cut scrap ($+3.5\%$): $+50.75\text{ MT}$.
   - Zinc galvanizing mass ($+4.5\%$): $+65.25\text{ MT}$.
   - Total Procurement Tonnage:
     $$W_{\text{total}} = 1450.0 \times (1 + 0.025 + 0.035 + 0.045) = 1450.0 \times 1.105 = \mathbf{1,602.25\text{ MT}}$$

---

## 4. Technical Interview Questions & Evaluator Rubrics

### Q1: What is "bolt thread run-out", and what happens if bolt length is selected with insufficient unthreaded shank length in a high-shear joint?
**Evaluator Rubric (Marks: 10):**
- **Full Marks (9-10):** Explains that structural bolts have an unthreaded cylindrical shank portion and a threaded portion. The shear capacity of a bolt depends on whether the shear failure plane passes through the solid shank area ($A_b = \frac{\pi}{4} d^2$) or through the threaded zone ($A_{nb} \approx 0.78 A_b$). If an engineer selects a bolt that is too short, the nut threads bottom out against the unthreaded shank before full clamping pressure is achieved (thread run-out). Conversely, if the threaded portion extends deep into the shear plane between the clamped plates, the shear capacity drops by **$22\%$** (from $A_b$ to $A_{nb}$), leading to bolt shear overstress.
- **Partial Marks (5-8):** Mentions that threads are weaker than the shank, but fails to explain thread run-out or the $22\%$ area reduction.
- **Fail (<5):** Claims threads make the joint stronger by interlocking.
