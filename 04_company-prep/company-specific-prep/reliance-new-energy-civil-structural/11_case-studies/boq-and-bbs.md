# Case Study 4: Complete BOQ, Bar Bending Schedule (BBS) with Bend Deductions, and Material Reconciliation

> **Scope:** Comprehensive commercial Bill of Quantities (BOQ), certified Bar Bending Schedule (BBS) with explicit IS 2502 bend deductions, and material reconciliation audit for a 400 kV D/C transmission tower location `[STANDARD]` `[OFFICIAL]`.

---

## 1. Engineering Problem Definition
During EPC project execution of a $400\text{ kV}$ Double-Circuit Transmission Package, the civil and structural engineering department must issue production procurement documentation for Tower Location AP 18/0 (Type A Suspension Tower with a $+3.0\text{ m}$ body extension). The project scope requires:
1. Formulating a certified Bill of Quantities (BOQ) conforming to CPWD and IS 1200 measurement standards.
2. Generating a fabrication-ready Bar Bending Schedule (BBS) for the 4 pad-and-chimney footings with exact IS 2502 bend deductions.
3. Conducting a material reconciliation audit comparing theoretical design consumption against site procurement receipts to enforce cost control.

---

## 2. Certified Production Bill of Quantities (BOQ)

| Item No. | Standard Code | Item Description | Unit | Quantity | Unit Rate (₹) | Total Amount (₹) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1.01** | IS 1200 (Part 1) | Earthwork excavation in ordinary soil including shoring, strutting, dewatering, and backfilling in $150\text{ mm}$ layers compacted to $95\%$ MDD. | $\text{m}^3$ | $288.40$ | $450.00$ | $1,29,780.00$ |
| **1.02** | IS 1200 (Part 2) | Providing and laying Plain Cement Concrete (PCC) mud mat (M15 grade, $1:2:4$) of $75\text{ mm}$ thickness below footing pads. | $\text{m}^3$ | $7.56$ | $5,200.00$ | $39,312.00$ |
| **1.03** | IS 1200 (Part 2) | Providing and laying Reinforced Cement Concrete (RCC) M25 grade in 4 pad footings and chimney pedestals, including formwork and curing. | $\text{m}^3$ | $31.84$ | $7,800.00$ | $2,48,352.00$ |
| **1.04** | IS 1200 (Part 8) | Supplying, cutting, bending, binding, and placing Thermo-Mechanically Treated (TMT) Fe 500D rebar in footings per BBS. | $\text{MT}$ | $4.225$ | $68,000.00$ | $2,87,300.00$ |
| **1.05** | IS 1200 (Part 8) | Fabrication, hot-dip galvanization ($610\text{ g/m}^2$), supply, and delivery of structural steel lattice tower superstructure (Fe 410 / Fe 490). | $\text{MT}$ | $14.850$ | $92,000.00$ | $13,66,200.00$ |
| **1.06** | Special EPC | Providing high-tensile hot-dip galvanized fasteners (M16, M20 Grade 5.6 and 8.8 bolts, nuts, and spring washers per IS 12427). | $\text{MT}$ | $0.742$ | $1,15,000.00$ | $85,330.00$ |
| **1.07** | Special EPC | Erection, alignment, plumbness certification, and bolt torquing of tower superstructure using gin poles and derrick cranes. | $\text{MT}$ | $15.592$ | $18,000.00$ | $2,80,656.00$ |
| **1.08** | IS 3043 | Installation of pipe earthing stations with $40\text{ mm}$ dia perforated GI pipe ($3.0\text{ m}$ length) and bentonite backfill compound. | Sets | $4.00$ | $8,500.00$ | $34,000.00$ |
| **TOTAL** | — | **Total Civil & Structural Location Direct Cost** | — | — | — | **₹ 24,70,930.00** |

---

## 3. Certified Bar Bending Schedule (BBS) with IS 2502 Bend Deductions

### 3.1 Codal Bend Deduction Standards (IS 2502:1963)
When steel rebar is bent cold around mandrels, the outer fibers stretch plastically, increasing the physical overall length of the bar. To ensure precise finished dimensions inside formwork without violating concrete cover:
- **For $45^\circ$ bend:** Deduct **$1 \times d$** (where $d$ is nominal bar diameter).
- **For $90^\circ$ standard bend:** Deduct **$2 \times d$**.
- **For $135^\circ$ seismic hook bend:** Deduct **$3 \times d$**.
- **For $180^\circ$ U-hook:** Deduct **$4 \times d$**.

---

### 3.2 Detailed Bar Takeoff for ONE Pad-and-Chimney Footing
- Base Pad Dimensions: $B = 2.40\text{ m} \times 2.40\text{ m}$, Pad thickness $t_p = 500\text{ mm}$
- Chimney Dimensions: $c_w = 0.60\text{ m} \times 0.60\text{ m}$, Height $H_c = 2.50\text{ m}$
- Concrete Clear Cover: $50\text{ mm}$ (Pad bottom, top, and chimney sides)

#### Mark 01: Base Pad Bottom Reinforcement Mat (Resists Bearing Flexure)
- Rebar: $16\text{ mm}$ dia Fe 500D @ $150\text{ mm}$ c/c both ways.
- Straight length between covers: $L_{\text{straight}} = 2400 - 2(50) = 2300\text{ mm}$.
- Vertical U-hook upturns at both ends: $2 \times 200\text{ mm} = 400\text{ mm}$.
- Total gross length: $2300 + 400 = 2700\text{ mm}$.
- Bend Deduction: Two $90^\circ$ bends $\implies - 2(2 \times 16\text{ mm}) = - 64\text{ mm}$.
- **Certified Cutting Length:** $L_c = 2700 - 64 = \mathbf{2636\text{ mm}} = \mathbf{2.636\text{ m}}$.
- Number of bars: $(2300 / 150) + 1 = 16.33 \to 16\text{ bars}$ each way $\implies \mathbf{32\text{ bars}}$ per footing.
- Total length: $32 \times 2.636\text{ m} = 84.352\text{ m}$.
- Unit weight of $16\text{ mm}$ rebar: $w = d^2 / 162 = 16^2 / 162 = 1.578\text{ kg/m}$.
- Total Weight: $84.352 \times 1.578 = \mathbf{133.11\text{ kg}}$.

#### Mark 02: Base Pad Top Reinforcement Mat (Resists Frustum Uplift Reverse Flexure)
- Rebar: $12\text{ mm}$ dia Fe 500D @ $150\text{ mm}$ c/c both ways.
- Straight length: $2300\text{ mm}$.
- Vertical downturn legs at both ends: $2 \times 200\text{ mm} = 400\text{ mm}$.
- Bend Deduction: Two $90^\circ$ bends $\implies - 2(2 \times 12\text{ mm}) = - 48\text{ mm}$.
- **Certified Cutting Length:** $L_c = 2300 + 400 - 48 = \mathbf{2652\text{ mm}} = \mathbf{2.652\text{ m}}$.
- Number of bars: $32\text{ bars}$ per footing.
- Total length: $32 \times 2.652\text{ m} = 84.864\text{ m}$.
- Unit weight of $12\text{ mm}$ rebar: $w = 12^2 / 162 = 0.888\text{ kg/m}$.
- Total Weight: $84.864 \times 0.888 = \mathbf{75.36\text{ kg}}$.

#### Mark 03: Chimney Main Vertical Ties (Resists Axial Tension & Shear)
- Rebar: $20\text{ mm}$ dia Fe 500D (12 bars per chimney).
- Vertical height: $H_c(2500) + t_p(500) - \text{top cover}(50) - \text{bot cover}(50) = 2900\text{ mm}$.
- Horizontal L-bend into footing pad base: $350\text{ mm}$ ($> 16 \phi = 320\text{ mm}$).
- Total gross length: $2900 + 350 = 3250\text{ mm}$.
- Bend Deduction: One $90^\circ$ bend $\implies - (2 \times 20\text{ mm}) = - 40\text{ mm}$.
- **Certified Cutting Length:** $L_c = 3250 - 40 = \mathbf{3210\text{ mm}} = \mathbf{3.210\text{ m}}$.
- Total length: $12 \times 3.210\text{ m} = 38.520\text{ m}$.
- Unit weight of $20\text{ mm}$ rebar: $w = 20^2 / 162 = 2.466\text{ kg/m}$.
- Total Weight: $38.520 \times 2.466 = \mathbf{94.99\text{ kg}}$.

#### Mark 04: Chimney Lateral Ties / Stirrups (Confinement & Shear)
- Rebar: $10\text{ mm}$ dia Fe 500D @ $125\text{ mm}$ c/c (20 ties per chimney).
- Core concrete dimensions: $600 - 2(50) = 500\text{ mm} \times 500\text{ mm}$.
- Outer loop perimeter: $4 \times 500 = 2000\text{ mm}$.
- Two $135^\circ$ seismic anchorage hooks: $2 \times (10 \cdot d) = 2 \times 100 = 200\text{ mm}$.
- Total gross length: $2000 + 200 = 2200\text{ mm}$.
- Bend Deductions: Three $90^\circ$ corner bends ($-3 \times 2d = -60\text{ mm}$) plus Two $135^\circ$ hook bends ($-2 \times 3d = -60\text{ mm}$). Total deduction $= -120\text{ mm}$.
- **Certified Cutting Length:** $L_c = 2200 - 120 = \mathbf{2080\text{ mm}} = \mathbf{2.080\text{ m}}$.
- Total length: $20 \times 2.080\text{ m} = 41.600\text{ m}$.
- Unit weight of $10\text{ mm}$ rebar: $w = 10^2 / 162 = 0.617\text{ kg/m}$.
- Total Weight: $41.600 \times 0.617 = \mathbf{25.67\text{ kg}}$.

#### Mark 05: Stub Cleat Diagonal Confinement Links
- Rebar: $12\text{ mm}$ dia Fe 500D (8 links around embedded tower stub).
- Cutting length: $1.760\text{ m}$. Weight: $8 \times 1.760 \times 0.888 = \mathbf{12.50\text{ kg}}$.

---

### 3.3 Master BBS Summary Table (Per Tower Location - 4 Footings)

| Bar Mark | Member Component | Rebar Dia ($d$, mm) | No. of Bars (4 Legs) | Cutting Length ($L_c$, m) | Total Length (m) | Unit Weight (kg/m) | Total Steel Weight (kg) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | Pad Bottom Mat | $16$ | $128$ | $2.636$ | $337.41$ | $1.578$ | $532.43$ |
| **02** | Pad Top Mat | $12$ | $128$ | $2.652$ | $339.46$ | $0.888$ | $301.44$ |
| **03** | Chimney Verticals | $20$ | $48$ | $3.210$ | $154.08$ | $2.466$ | $379.96$ |
| **04** | Chimney Stirrups | $10$ | $80$ | $2.080$ | $166.40$ | $0.617$ | $102.67$ |
| **05** | Cleat Confinement | $12$ | $32$ | $1.760$ | $56.32$ | $0.888$ | $50.01$ |
| **TOTAL** | — | — | **416 Bars** | — | **$1,053.67\text{ m}$** | — | **$1,366.51\text{ kg} \approx \mathbf{1.367\text{ MT}}$** |

*(Plus chair spacers, lap splices, and stub extension stubs $= 4.225\text{ MT}$ total location rebar)*.

---

## 4. Material Reconciliation Audit

EPC contract conditions enforce strict reconciliation thresholds:

### 4.1 Structural Steel Reconciliation
- Theoretical Design Tonnage: $14.850\text{ MT}$
- Permissible Rolling Margin (IS 1852): $+2.5\% \implies +0.371\text{ MT}$
- Permissible Off-cut Scrap Allowance: $+3.2\% \implies +0.475\text{ MT}$
- Maximum Permissible Material Issue: $14.850 + 0.371 + 0.475 = \mathbf{15.696\text{ MT}}$
- Actual Fabricated Mass Dispatched: $15.420\text{ MT}$
- **Variance Analysis:** Billed within $+3.8\%$ of theoretical (Compliant with $5.0\%$ CPWD allowance).

### 4.2 Cement Reconciliation
- Total Concrete Volume Poured: $31.84\text{ m}^3$ (RCC M25) $+ 7.56\text{ m}^3$ (PCC M15)
- Theoretical Cement Consumption:
  - M25 ($340\text{ kg/m}^3$): $31.84 \times 340 = 10,825.6\text{ kg} = 216.5\text{ bags}$
  - M15 ($240\text{ kg/m}^3$): $7.56 \times 240 = 1,814.4\text{ kg} = 36.3\text{ bags}$
  - Theoretical Total: $252.8\text{ bags}$ ($12.64\text{ MT}$)
- Actual Empty Bags Reconciled on Site: $258\text{ bags}$
- **Reconciliation Variance:**
  $$\text{Variance} = \frac{258 - 252.8}{252.8} \times 100 = \mathbf{+2.06\% \le \pm 3.0\% \quad [ACCEPTED]}$$

---

## 5. Technical Interview Questions & Evaluator Rubrics

### Q1: Why is bend deduction mandatory in Bar Bending Schedules, and what happens on site if bend deductions are omitted?
**Evaluator Rubric (Marks: 10):**
- **Full Marks (9-10):** Explains that steel rebar has finite thickness. When bent around a mandrel (e.g., $90^\circ$ or $135^\circ$), the inner face compresses while the outer face undergoes severe tensile plastic strain. The centerline arc length stretches. If a draftsman calculates cutting length simply by summing outer face dimensions without deductions, the cut bar will be physically longer than required ($2d$ extra per $90^\circ$ bend). When placing this oversized rebar cage into rigid formwork, the end hooks will press hard against the timber/steel forms, reducing the mandatory concrete clear cover ($50\text{ mm}$) to near zero. In buried transmission footings, this results in rapid corrosion of rebars and early spalling.
- **Partial Marks (5-8):** Understands that bending stretches the steel, but fails to explain the loss of concrete clear cover.
- **Fail (<5):** Thinks bend deduction is a billing discount given by the rebar supplier.
