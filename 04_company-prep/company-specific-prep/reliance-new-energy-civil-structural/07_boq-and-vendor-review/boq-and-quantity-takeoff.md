# Bill of Quantities (BOQ), Parametric Line Estimation & IS 1200 Standards

> **Scope:** Engineering Bill of Quantities (BOQ) preparation, parametric estimation models per kilometer of line, standardized item descriptions, CPWD / IS 1200 measurement rules, and contractor progress certification `[STANDARD]` `[OFFICIAL]`.

---

## 1. Engineering Fundamentals & Commercial Structure

In overhead transmission line EPC infrastructure, the civil/structural Bill of Quantities serves as the legal and commercial contract governing procurement, billing, and progress certification:
1. **Discretization of Construction Works:**
   - **Civil Substructure (Footings):** Discretized by physical volume of excavation ($\text{m}^3$), plain concrete mud mat ($\text{m}^3$), reinforced concrete footings ($\text{m}^3$), rebar tonnage ($\text{MT}$), and backfilling ($\text{m}^3$).
   - **Superstructure (Lattice Towers):** Measured exclusively by weight in Metric Tonnes ($\text{MT}$) of fabricated and hot-dip galvanized steel members, including bolts, nuts, and washers.
   - **Stringing Works:** Discretized into conductor and groundwire running route-kilometers ($\text{km}$) or phase-kilometers.
2. **Measurement Standards:** Governed by **IS 1200 (Methods of Measurement of Building and Civil Engineering Works)** and CPWD Specifications, strictly enforcing neat pit lines without arbitrary excavation allowances `[STANDARD]`.

---

## 2. Parametric Line Estimation Formulations (Per Route km)

For initial feasibility budgeting of a $400\text{ kV}$ Double-Circuit line (typical ruling span $L_r = 380\text{ m} - 400\text{ m}$, averaging $2.60\text{ towers/km}$ with $75\%$ suspension towers and $25\%$ tension/angle towers):

### 2.1 Structural Steel Superstructure Tonnage ($W_{\text{steel}}$):
$$W_{\text{steel}} \approx N_{\text{towers}} \cdot \left[ 0.75 \cdot W_{\text{susp}} + 0.25 \cdot W_{\text{tension}} \right] \quad [\text{MT/km}]$$
For $400\text{ kV}$ D/C ($W_{\text{susp}} \approx 13.5\text{ MT}, W_{\text{tension}} \approx 25.0\text{ MT}$):
$$W_{\text{steel}} \approx 2.60 \cdot [0.75(13.5) + 0.25(25.0)] = 2.60 \cdot [10.125 + 6.25] = 2.60 \cdot 16.375 \approx \mathbf{42.58\text{ MT/km}}$$

### 2.2 Concrete Foundation Volume ($V_{\text{conc}}$):
$$V_{\text{conc}} \approx N_{\text{towers}} \cdot \left[ 0.75 \cdot V_{\text{found,susp}} + 0.25 \cdot V_{\text{found,tension}} \right] \quad [\text{m}^3\text{/km}]$$
For standard soil ($V_{\text{susp}} \approx 24.0\text{ m}^3, V_{\text{tension}} \approx 45.0\text{ m}^3$):
$$V_{\text{conc}} \approx 2.60 \cdot [0.75(24.0) + 0.25(45.0)] = 2.60 \cdot [18.0 + 11.25] = 2.60 \cdot 29.25 \approx \mathbf{76.05\text{ m}^3\text{/km}}$$

### 2.3 Reinforcement Steel Rebar Tonnage ($W_{\text{rebar}}$):
$$W_{\text{rebar}} \approx V_{\text{conc}} \times \left( 100 - 110\text{ kg rebar / m}^3 \text{ concrete} \right) \times 10^{-3} \approx 76.05 \times 0.105 \approx \mathbf{7.98\text{ MT/km}}$$

### 2.4 Conductor Length ($L_{\text{cond}}$):
For twin-bundle Double-Circuit ($2 \text{ circuits} \times 3 \text{ phases} \times 2 \text{ sub-conductors} = 12 \text{ sub-conductors}$):
$$\mathbf{L_{\text{cond}} = 1.03 \cdot (12) \cdot L_{\text{route}} = \mathbf{12.36\text{ km of sub-conductor per route km}}}$$
*(The $+3\%$ allowance covers $2\%$ catenary sag curvature and $1\%$ jumper loops and stringing off-cuts).*

---

## 3. Standardized BOQ Line Items & IS 1200 Measurement Rules

| Item No. | IS 1200 Part | Description of Civil / Structural Work | Unit | Measurement Rules & Billing Basis |
| :--- | :--- | :--- | :--- | :--- |
| **1.01** | Part 1 | Earthwork excavation in all types of soil (except hard rock) for tower footings. | $\text{m}^3$ | Neat pit volume calculated as base pad dimensions $+ 150\text{ mm}$ side shuttering clearance $\times$ depth. No extra allowance for unauthorized over-excavation. |
| **1.02** | Part 1 | Earthwork excavation in hard rock requiring controlled blasting or chiseling. | $\text{m}^3$ | Measured by neat cross-sectional pit volume, or stack measurement with mandatory $40\%$ void deduction. |
| **1.03** | Part 2 | Plain Cement Concrete (PCC M15) mud mat ($75\text{ mm}$ thick) below base pads. | $\text{m}^3$ | Plan area of mud mat $\times$ nominal thickness ($0.075\text{ m}$). |
| **1.04** | Part 2 | Reinforced Cement Concrete (RCC M25) in footing base pads and chimneys. | $\text{m}^3$ | Theoretical neat volume shown on approved drawings. No deduction made for embedded steel rebar or tower stubs. |
| **1.05** | Part 8 | Thermo-Mechanically Treated (TMT Fe 500D) rebar cutting, bending, and placing. | $\text{MT}$ | Calculated strictly from approved Bar Bending Schedule (BBS) based on standard nominal weight ($d^2/162$). Binding wire and chairs not measured separately. |
| **1.06** | Part 8 | Fabricated, galvanized structural steel lattice tower superstructure (Fe 410 / Fe 490). | $\text{MT}$ | Net theoretical mass of angle sections and gusset plates from approved shop drawings, plus $2.5\%$ rolling margin. |
| **1.07** | Special Item | Erection and alignment of galvanized steel towers using gin poles or derrick cranes. | $\text{MT}$ | Tonnage of tower erected and certified vertical by total station survey plumb check ($\le 1:360$). |

---

## 4. Fully Worked Numerical Example: 10 km Line BOQ Takeoff

### Problem Statement
A $10.0\text{ km}$ section of a $400\text{ kV}$ Double-Circuit transmission line comprises:
- 20 nos. Type A Suspension Towers ($W_{\text{steel}} = 13.5\text{ MT}, V_{\text{conc}} = 24.0\text{ m}^3$ each).
- 6 nos. Type B/C Tension/Angle Towers ($W_{\text{steel}} = 25.0\text{ MT}, V_{\text{conc}} = 45.0\text{ m}^3$ each).
- Conductor: Twin ACSR Moose ($12$ sub-conductors per span).
- Rebar density: $105\text{ kg/m}^3$ of concrete.
- Mud mat (PCC M15): $1.8\text{ m}^3$ per suspension tower, $3.2\text{ m}^3$ per tension tower.
- Unit Rates: Earthwork = ₹ 450/$\text{m}^3$; PCC M15 = ₹ 5,200/$\text{m}^3$; RCC M25 = ₹ 7,800/$\text{m}^3$; Rebar = ₹ 68,000/MT; Steel Superstructure Supply = ₹ 92,000/MT; Tower Erection = ₹ 18,000/MT.

**Calculate:** The total quantities and estimated civil/structural direct cost for the 10 km package.

---

### Step-by-Step Quantity Takeoff:
1. **Structural Steel Superstructure Tonnage:**
   $$W_{\text{steel}} = (20 \times 13.5\text{ MT}) + (6 \times 25.0\text{ MT}) = 270.0 + 150.0 = \mathbf{420.0\text{ MT}}$$
2. **RCC Concrete Volume (Footings + Chimneys):**
   $$V_{\text{rcc}} = (20 \times 24.0\text{ m}^3) + (6 \times 45.0\text{ m}^3) = 480.0 + 270.0 = \mathbf{750.0\text{ m}^3}$$
3. **PCC Mud Mat Volume:**
   $$V_{\text{pcc}} = (20 \times 1.8\text{ m}^3) + (6 \times 3.2\text{ m}^3) = 36.0 + 19.2 = \mathbf{55.2\text{ m}^3}$$
4. **Rebar Steel Tonnage:**
   $$W_{\text{rebar}} = 750.0\text{ m}^3 \times 105\text{ kg/m}^3 \times 10^{-3} = \mathbf{78.75\text{ MT}}$$
5. **Earthwork Excavation Volume (Neat Pit):**
   Average excavation is $\approx 6.0\text{ m}^3$ per $\text{m}^3$ of footing concrete:
   $$V_{\text{excav}} = 750.0 \times 6.0 = \mathbf{4,500.0\text{ m}^3}$$
6. **Conductor Length:**
   $$L_{\text{cond}} = 1.03 \times 12 \times 10.0\text{ km} = \mathbf{123.60\text{ km of sub-conductor}}$$

---

### Itemized Cost Estimation Table:
- Earthwork: $4,500\text{ m}^3 \times ₹ 450 = \mathbf{₹ 20,25,000}$
- PCC Mud Mat: $55.2\text{ m}^3 \times ₹ 5,200 = \mathbf{₹ 2,87,040}$
- RCC M25 Concrete: $750.0\text{ m}^3 \times ₹ 7,800 = \mathbf{₹ 58,50,000}$
- Rebar Steel: $78.75\text{ MT} \times ₹ 68,000 = \mathbf{₹ 53,55,000}$
- Structural Steel Superstructure: $420.0\text{ MT} \times ₹ 92,000 = \mathbf{₹ 3,86,40,000}$
- Tower Erection & Torquing: $420.0\text{ MT} \times ₹ 18,000 = \mathbf{₹ 75,60,000}$
- **Total Estimated Direct Cost (10 km Line):** **₹ 5,97,17,040.00** ($\approx \mathbf{₹ 59.72\text{ Lakhs / km}}$).

---

## 5. Technical Interview Questions & Evaluator Rubrics

### Q1: In transmission line foundation contracts, why does IS 1200 forbid contractors from claiming payment for over-excavation beyond the neat pit line?
**Evaluator Rubric (Marks: 10):**
- **Full Marks (9-10):** Explains that in transmission line pad-and-chimney footings, uplift pullout resistance is derived from the undisturbed in-situ shear strength of the native subsoil forming the inverted frustum envelope. If a contractor over-excavates a wide, sloppy crater, native consolidated soil with high cohesion and friction is removed and replaced with loose, uncompacted backfill. This destroys the natural frustum shear planes and slashes uplift safety. Paying the contractor for over-excavation would financially reward a defective construction practice that actively undermines the structural safety of the transmission line.
- **Partial Marks (5-8):** Mentions that over-excavation wastes concrete or backfill, but fails to explain the loss of native in-situ soil uplift resistance.
- **Fail (<5):** Thinks it is purely an arbitrary accounting deduction.
