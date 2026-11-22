# Bar Bending Schedules (BBS) & Transmission Foundation Detailing (IS 2502 & IS 456)

> **Scope:** Bar Bending Schedule (BBS) formulation, IS 2502 bend deduction principles, tension development lengths ($L_d$), stub cleat shear-bearing load transfer, and complete fabrication-ready reinforcement detailing `[STANDARD]` `[OFFICIAL]`.

---

## 1. Engineering Fundamentals & Detailing Mechanics

Reinforcement detailing in transmission line civil engineering requires absolute precision:
1. **Geometric Confinement inside Shuttered Footings:** Unlike wide building slabs, tower footings consist of compact base pads ($2.0\text{ m} - 3.5\text{ m}$) surmounted by narrow vertical chimneys ($0.5\text{ m} - 0.8\text{ m}$). An error of even $25\text{ mm}$ in rebar cutting length causes rebars to hit formwork edges, destroying mandatory clear cover ($50\text{ mm}$).
2. **IS 2502 Bend Elongation Physics:** Cold bending of high-strength TMT rebar (Fe 500D) around standard bending pins produces outer fiber plastic stretch. To guarantee that finished bent rebar dimensions match architectural drawings, **bend deductions must be subtracted from nominal cutting lengths**.
3. **Anchor Stub Interface:** The galvanized steel tower stub angle extends deep into the concrete chimney. Mechanical stub shear cleats must clear vertical chimney rebars and lateral stirrups without rebar congestion or honeycombing during concrete vibratory compaction `[STANDARD]`.

```
BEND DEDUCTION PRINCIPLES (IS 2502:1963):
 45 deg Bend:  Deduct 1 x d (d = nominal rebar diameter)
 90 deg Bend:  Deduct 2 x d
 135 deg Hook: Deduct 3 x d
 180 deg Hook: Deduct 4 x d

  ┌────────────────────────────────────────────────────────┐
  │ ◄───────────────── A (Straight Length) ──────────────► │
  │                                                        │
  │                                                        │ B (Hook)
  │                                                        │
  └────────────────────────────────────────────────────────┘
  Cutting Length Lc = A + B - (2 x d)
```

---

## 2. Governing Equations

### 2.1 Tension Development Length ($L_d$) per IS 456 Clause 26.2.1
To prevent rebar pullout bond failure under ultimate tension:
$$\mathbf{L_d = \frac{\phi \cdot \sigma_s}{4 \cdot \tau_{bd}}}$$
where:
- $\phi$: Nominal rebar diameter ($\text{mm}$).
- $\sigma_s$: Stress in bar at design load ($0.87 f_y = 0.87 \times 500 = 435.0\text{ N/mm}^2$).
- $\tau_{bd}$: Design bond stress in plain bars per Table 43 ($1.40\text{ N/mm}^2$ for M25 concrete), increased by **$60\%$ for deformed HYSD bars**:
  $$\tau_{bd} = 1.40 \times 1.60 = \mathbf{2.24\text{ N/mm}^2}$$
  $$\mathbf{L_d = \frac{\phi \times 435.0}{4 \times 2.24} = \frac{435.0}{8.96} \phi \approx \mathbf{48.55 \, \phi \approx 49 \, \phi}}$$
For $20\text{ mm}$ bar: $L_d = 49 \times 20 = \mathbf{980\text{ mm}}$.

---

### 2.2 Rebar Weight Formulation
The theoretical mass per meter ($w_s$) of standard circular steel rebar of diameter $d$ (in mm) based on steel density $\rho_s = 7850\text{ kg/m}^3$:
$$\mathbf{w_s = \frac{\pi}{4} \cdot \left(\frac{d}{1000}\right)^2 \times 7850 = \frac{d^2}{162.28} \approx \mathbf{\frac{d^2}{162} \quad [\text{kg/m}]}}$$

---

## 3. Step-by-Step BBS Preparation Methodology

```
Step 1: Extract Member Out-to-Out Concrete Dimensions from Approved Foundation Drawings
Step 2: Deduct Specified Clear Concrete Covers (50 mm for pad bottom, top, and chimney faces)
Step 3: Establish Rebar Mark Numbers by Structural Function (Bottom mat, Top mat, Verticals, Stirrups)
Step 4: Calculate True Straight Runs and Standard Hook/Bend Geometry
Step 5: Apply IS 2502 Bend Deductions (Subtract 2d for 90 deg, 3d for 135 deg) to Obtain Cutting Length Lc
Step 6: Compute Number of Rebars Based on Center-to-Center Spacing (No. = [Span / Spacing] + 1)
Step 7: Calculate Total Length and Total Weight (Length * w_s)
Step 8: Tabulate Final Production BBS Schedule with Bar Shape Bending Diagrams
```

---

## 4. Fully Worked Numerical Example: Complete Footing BBS

### Problem Statement
Generate the certified Bar Bending Schedule for the 4 corner footings of a $400\text{ kV}$ Double-Circuit Suspension Tower:
- Footing Size (per leg): Square Pad $B = 2.40\text{ m} \times 2.40\text{ m}$, Pad thickness $t_p = 500\text{ mm}$.
- Chimney Size: $c_w = 0.60\text{ m} \times 0.60\text{ m}$, Height $H_c = 2.50\text{ m}$.
- Concrete Clear Cover: $50\text{ mm}$ all around.
- Materials: Fe 500D rebar, M25 concrete.

---

### Step-by-Step Rebar Calculations (For One Leg Footing)

#### Mark 01: Base Pad Bottom Mesh ($16\text{ mm}$ dia @ $150\text{ mm}$ c/c both ways)
- Horizontal run: $L_{\text{horiz}} = 2400 - 2(50) = 2300\text{ mm}$.
- Vertical end hooks: $2 \times 200\text{ mm} = 400\text{ mm}$.
- Gross length: $2300 + 400 = 2700\text{ mm}$.
- Bend Deduction: Two $90^\circ$ bends $\implies - 2(2 \times 16) = - 64\text{ mm}$.
- **Certified Cutting Length:** $L_c = 2700 - 64 = \mathbf{2636\text{ mm}} = \mathbf{2.636\text{ m}}$.
- Number of bars: $(2300 / 150) + 1 = 16.33 \to 16\text{ bars}$ each way $\implies \mathbf{32\text{ bars}}$ per leg.
- Total Length: $32 \times 2.636 = 84.35\text{ m}$.
- Weight ($16^2 / 162 = 1.578\text{ kg/m}$): $84.35 \times 1.578 = \mathbf{133.11\text{ kg}}$.

#### Mark 02: Base Pad Top Mesh ($12\text{ mm}$ dia @ $150\text{ mm}$ c/c both ways)
- Horizontal run: $2300\text{ mm}$.
- Vertical downward legs: $2 \times 200\text{ mm} = 400\text{ mm}$.
- Bend Deduction: Two $90^\circ$ bends $\implies - 2(2 \times 12) = - 48\text{ mm}$.
- **Certified Cutting Length:** $L_c = 2300 + 400 - 48 = \mathbf{2652\text{ mm}} = \mathbf{2.652\text{ m}}$.
- Number of bars: $\mathbf{32\text{ bars}}$ per leg.
- Total Length: $32 \times 2.652 = 84.86\text{ m}$.
- Weight ($12^2 / 162 = 0.888\text{ kg/m}$): $84.86 \times 0.888 = \mathbf{75.36\text{ kg}}$.

#### Mark 03: Chimney Main Vertical Reinforcement ($20\text{ mm}$ dia, 12 bars)
- Vertical height: $H_c(2500) + t_p(500) - \text{top cover}(50) - \text{bot cover}(50) = 2900\text{ mm}$.
- Horizontal L-bend into footing pad base: $350\text{ mm}$ ($> 16 \phi = 320\text{ mm}$).
- Gross length: $2900 + 350 = 3250\text{ mm}$.
- Bend Deduction: One $90^\circ$ bend $\implies - (2 \times 20) = - 40\text{ mm}$.
- **Certified Cutting Length:** $L_c = 3250 - 40 = \mathbf{3210\text{ mm}} = \mathbf{3.210\text{ m}}$.
- Number of bars: $\mathbf{12\text{ bars}}$ per leg.
- Total Length: $12 \times 3.210 = 38.52\text{ m}$.
- Weight ($20^2 / 162 = 2.466\text{ kg/m}$): $38.52 \times 2.466 = \mathbf{94.99\text{ kg}}$.

#### Mark 04: Chimney Lateral Stirrups ($10\text{ mm}$ dia @ $125\text{ mm}$ c/c, 20 ties)
- Core perimeter: $600 - 2(50) = 500\text{ mm} \implies 4 \times 500 = 2000\text{ mm}$.
- Two $135^\circ$ seismic anchorage hooks: $2 \times 10d = 2 \times 100 = 200\text{ mm}$.
- Gross length: $2000 + 200 = 2200\text{ mm}$.
- Bend Deductions: Three $90^\circ$ bends ($-3 \times 2d = -60\text{ mm}$) + Two $135^\circ$ hooks ($-2 \times 3d = -60\text{ mm}$) $\implies -120\text{ mm}$.
- **Certified Cutting Length:** $L_c = 2200 - 120 = \mathbf{2080\text{ mm}} = \mathbf{2.080\text{ m}}$.
- Number of ties: $(2500 / 125) = \mathbf{20\text{ ties}}$ per leg.
- Total Length: $20 \times 2.080 = 41.60\text{ m}$.
- Weight ($10^2 / 162 = 0.617\text{ kg/m}$): $41.60 \times 0.617 = \mathbf{25.67\text{ kg}}$.

#### Mark 05: Stub Cleat Diagonal Links ($12\text{ mm}$ dia, 8 links)
- Cutting length: $\mathbf{1.760\text{ m}}$. Weight: $8 \times 1.760 \times 0.888 = \mathbf{12.50\text{ kg}}$.

---

### Master BBS Table (Per Tower Location - 4 Footings)

| Mark | Description | Dia ($\text{mm}$) | Shape Diagram | No. per Leg | Total No. (4 Legs) | Cutting Length ($L_c$, m) | Total Length (m) | Unit Wt (kg/m) | Total Wt (kg) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | Pad Bottom Mat | $16$ | `[____]` U-Bar | $32$ | $128$ | $2.636$ | $337.41$ | $1.578$ | $532.43$ |
| **02** | Pad Top Mat | $12$ | `]----[` Inv U-Bar | $32$ | $128$ | $2.652$ | $339.46$ | $0.888$ | $301.44$ |
| **03** | Chimney Verticals | $20$ | `L` Bent Bar | $12$ | $48$ | $3.210$ | $154.08$ | $2.466$ | $379.96$ |
| **04** | Chimney Stirrups | $10$ | `[ ]` Closed Hoop | $20$ | $80$ | $2.080$ | $166.40$ | $0.617$ | $102.67$ |
| **05** | Stub Cleat Links | $12$ | `O` Diamond Link | $8$ | $32$ | $1.760$ | $56.32$ | $0.888$ | $50.01$ |
| **TOTAL**| — | — | — | **104** | **416** | — | **$1053.67\text{ m}$** | — | **$1366.51\text{ kg}$** |

---

## 5. Technical Interview Questions & Evaluator Rubrics

### Q1: Why do seismic ties in chimneys require $135^\circ$ hooks with $10d$ extension rather than standard $90^\circ$ hooks?
**Evaluator Rubric (Marks: 10):**
- **Full Marks (9-10):** Explains that under cyclic lateral shear and dynamic torsion (such as broken-wire shock loads or earthquake shaking), the outer concrete cover spalls away. When spalling occurs, standard $90^\circ$ hooks lose their confinement and pop open, releasing the longitudinal vertical rebar and causing catastrophic shear failure of the chimney core. A $135^\circ$ hook anchors the tie deep into the confined core concrete. The $10d$ extension ensures full mechanical anchorage within the core, maintaining concrete confinement and shear integrity even after complete loss of outer cover.
- **Partial Marks (5-8):** Mentions that $135^\circ$ hooks hold better, but fails to explain cover spalling or core confinement.
- **Fail (<5):** Thinks $135^\circ$ is used only because it looks neater.
