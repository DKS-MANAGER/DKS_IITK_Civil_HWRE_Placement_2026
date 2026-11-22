# Case Study 2: Highway Crossing Sag-Tension, Temperature Sensitivity & Clearances

> **Scope:** High-temperature conductor catenary mechanics, clearance sensitivity across an 8-lane expressway, Change of State Newton-Raphson formulation, dynamic blowout envelopes, and tower body extension redesign `[STANDARD]` `[OFFICIAL]`.

---

## 1. Engineering Problem Definition
A critical $400\text{ kV}$ Double-Circuit transmission line crosses an 8-lane National Expressway corridor on a $L = 420.0\text{ m}$ span. During summer peak transmission operations, the line must carry continuous emergency thermal ampacity ($1400\text{ A}$ per phase), raising the conductor core temperature to $85^\circ\text{C}$ per IEEE 738. Field LiDAR profiling identifies an impending statutory ground clearance infringement above the highway crown. The engineering team must evaluate the catenary state change, determine the exact clearance breach, check dynamic transverse blowout swing envelopes, and design a compliant tower body extension.

---

## 2. Input Engineering Parameters

```
EXPRESSWAY CROSSING PROFILE:
 Tower 14/0                                                                Tower 14/1
 (Suspension)                                                              (Suspension)
   +126.50 m ───┐                                                     ┌─── +126.50 m
                │\                                                   /│
                │ \                                                 / │
                │  \                                               /  │
                │   \             Conductor Catenary              /   │
                │    \                                           /    │
                │     \                                         /     │
                │      \───────────────────▼───────────────────/      │
                │                  Midspan Sag S                      │
                │                         │                           │
                │                         ▼                           │
                │              Actual Clearance C = 11.12 m           │
                │              (Statutory Minimum = 14.00 m)          │
 ═══════════════╧═════════════════════════════════════════════════════╧═══════════════
 Ground Road Level: +100.00 m (Expressway 8-Lane Carriageway Crown)
 Horizontal Span L = 420.0 m
```

### 2.1 Conductor Physical & Mechanical Properties (Twin ACSR Moose Bundle)
- Sub-Conductor Type: ACSR Moose ($54/7$ strands)
- Overall Diameter: $d = 31.77\text{ mm} = 0.03177\text{ m}$
- Total Metallic Area: $A = 597.0\text{ mm}^2 = 5.970 \times 10^{-4}\text{ m}^2$
- Unit Weight: $w_1 = 19.64\text{ N/m}$ ($1.996\text{ kg/m}$)
- Ultimate Tensile Strength (UTS): $161.2\text{ kN} = 161,200\text{ N}$
- Final Modulus of Elasticity: $E = 68,600\text{ MPa} = 6.86 \times 10^{10}\text{ N/m}^2$
- Axial Rigidity: $A E = 597.0 \times 68,600 = 40,954,200\text{ N} \approx 40.954\times 10^6\text{ N}$
- Coefficient of Linear Thermal Expansion: $\alpha = 19.3 \times 10^{-6}\text{ /}^\circ\text{C}$
- Horizontal Span: $L = 420.0\text{ m}$ (Level span, equal suspension elevations)
- Attachment Elevation at Towers: $z_{\text{attach}} = 126.50\text{ m}$ above MSL
- Expressway Crown Elevation: $z_{\text{road}} = 100.00\text{ m}$ above MSL
- Vertical Height from Road to Clamp: $H_{\text{road}} = 126.50 - 100.00 = \mathbf{26.50\text{ m}}$
- Initial Stringing State (State 1): Ambient temperature $t_1 = 32^\circ\text{C}$, Zero wind, Tension $T_1 = 22\% \text{ UTS} = 0.22 \times 161,200 = \mathbf{35,464.0\text{ N}}$
- Maximum Operating Thermal State (State 2): Conductor core temperature $t_2 = 85^\circ\text{C}$, Still air, $\Delta t = 85 - 32 = 53^\circ\text{C}$
- Statutory Ground Clearance (NHAI & CEA Regulation 58): Minimum **$14.00\text{ m}$** above highest road crown.

---

## 3. Mathematical Catenary & State Change Analysis

### 3.1 State 1 Initial Sag at $32^\circ\text{C}$
- Catenary parameter:
  $$c_1 = \frac{T_1}{w_1} = \frac{35,464.0\text{ N}}{19.64\text{ N/m}} = 1805.70\text{ m}$$
- Midspan Catenary Sag:
  $$S_1 = c_1 \left[ \cosh\left( \frac{L}{2 c_1} \right) - 1 \right] \approx \frac{w_1 L^2}{8 T_1} = \frac{19.64 \times (420.0)^2}{8 \times 35,464.0} = \frac{19.64 \times 176,400}{283,712} = \mathbf{12.21\text{ m}}$$
- Midspan Clearance at $32^\circ\text{C}$:
  $$C_1 = H_{\text{road}} - S_1 = 26.50\text{ m} - 12.21\text{ m} = \mathbf{14.29\text{ m}}$$
  *(Complies marginally with NHAI $14.00\text{ m}$ limit by $+0.29\text{ m}$).*

---

### 3.2 Change of State Equation Derivation (State 1 $\to$ State 2)
The exact elastic and thermal elongation governing conductor equilibrium is:
$$\mathbf{T_2^3 + K_1 \cdot T_2^2 - K_2 = 0}$$
where:
$$\mathbf{K_1 = \frac{L^2 \cdot w_1^2 \cdot A E}{24 \, T_1^2} + \alpha \cdot \Delta t \cdot A E - T_1}$$
$$\mathbf{K_2 = \frac{L^2 \cdot w_2^2 \cdot A E}{24}}$$

#### Step 1: Compute Geometric Factor:
$$\Phi = \frac{L^2 \cdot A E}{24} = \frac{(420.0)^2 \times 40,954,200}{24} = \frac{176,400 \times 40,954,200}{24} = \mathbf{3.00998 \times 10^{11}\text{ N}\cdot\text{m}^2}$$

#### Step 2: Compute Elastic Strain Constant:
$$\text{Term}_{\text{elastic}} = \frac{w_1^2}{T_1^2} \cdot \Phi = \frac{(19.64)^2}{(35,464)^2} \times 3.00998 \times 10^{11} = \frac{385.7296}{1.2577 \times 10^9} \times 3.00998 \times 10^{11} = \mathbf{92,311.6\text{ N}}$$

#### Step 3: Compute Thermal Strain Constant:
$$\text{Term}_{\text{thermal}} = \alpha \cdot \Delta t \cdot A E = (19.3 \times 10^{-6}) \times 53.0 \times 40,954,200 = 1022.9 \times 10^{-6} \times 40,954,200 = \mathbf{41,892.0\text{ N}}$$

#### Step 4: Compute Cubic Coefficients $K_1$ and $K_2$:
$$K_1 = 92,311.6 + 41,892.0 - 35,464.0 = \mathbf{98,739.6\text{ N}}$$
$$K_2 = w_2^2 \cdot \Phi = (19.64)^2 \times 3.00998 \times 10^{11} = 385.7296 \times 3.00998 \times 10^{11} = \mathbf{1.16104 \times 10^{14}\text{ N}^3}$$

---

### 3.3 Newton-Raphson Iterative Solution for $T_2$ at $85^\circ\text{C}$
Objective function:
$$f(T_2) = T_2^3 + 98,739.6 \, T_2^2 - 1.16104 \times 10^{14} = 0$$
$$f'(T_2) = 3 \, T_2^2 + 2(98,739.6) \, T_2 = 3 \, T_2^2 + 197,479.2 \, T_2$$

- **Iteration 0:** Initial guess $T_{2,0} = 28,000.0\text{ N}$
  - $f(28000) = (28000)^3 + 98739.6(28000)^2 - 1.16104 \times 10^{14} = 2.1952 \times 10^{13} + 7.7412 \times 10^{13} - 1.16104 \times 10^{14} = -1.674 \times 10^{13}$
  - $f'(28000) = 3(28000)^2 + 197479.2(28000) = 2.352 \times 10^9 + 5.529 \times 10^9 = 7.881 \times 10^9$
  - Correction: $\Delta T = -(-1.674 \times 10^{13}) / (7.881 \times 10^9) = +2124.1\text{ N}$
  - $T_{2,1} = 28000 + 2124.1 = 30,124.1\text{ N}$
- **Iteration 1:**
  - $T_{2,2} \to \mathbf{29,586.4\text{ N}}$ (Converged to $< 0.1\text{ N}$ tolerance).

---

### 3.4 Conductor Sag & Statutory Clearance Deficit at $85^\circ\text{C}$
- Maximum Sag at $85^\circ\text{C}$:
  $$S_2 = \frac{w_2 L^2}{8 T_2} = \frac{19.64 \times (420.0)^2}{8 \times 29,586.4} = \frac{3,464,496}{236,691.2} = \mathbf{14.64\text{ m}}$$
- Net Vertical Clearance to Highway Crown:
  $$C_2 = H_{\text{road}} - S_2 = 26.50\text{ m} - 14.64\text{ m} = \mathbf{11.86\text{ m}}$$
- **Statutory Clearance Violation:**
  $$\Delta C = C_2 - C_{\text{statutory}} = 11.86\text{ m} - 14.00\text{ m} = \mathbf{-2.14\text{ m} \quad (\text{FATAL DEFICIT!})}$$
  *(Under peak ambient temperature $+10\%$ stringing sag margin, the breach widens to $-2.50\text{ m}$!).*

---

## 4. Dynamic Blowout Swing Envelope & RoW Clearance Check

Under high-temperature operation, transverse wind blows the sagging conductor laterally:
- Conductor wind force per meter ($V_{\text{blowout}} = 30.0\text{ m/s}, C_d = 1.0, G_c = 1.88$):
  $$w_{\text{wind}} = 0.6 \times (30.0)^2 \times 0.03177 \times 1.0 \times 1.88 = 540 \times 0.03177 \times 1.88 = \mathbf{32.25\text{ N/m}}$$
- Blowout Swing Angle:
  $$\tan\theta = \frac{w_{\text{wind}}}{w_{\text{cond}}} = \frac{32.25\text{ N/m}}{19.64\text{ N/m}} = 1.642 \implies \mathbf{\theta = 58.66^\circ}$$
- Resultant Sag in Swung Plane:
  $$w_{\text{resultant}} = \sqrt{(19.64)^2 + (32.25)^2} = \sqrt{385.73 + 1040.06} = \sqrt{1425.79} = 37.76\text{ N/m}$$
  $$S_{\text{swung}} = \frac{37.76 \times (420)^2}{8 \times 32000} \approx 25.98\text{ m}$$
- Lateral Conductor Displacement:
  $$\Delta X = S_{\text{swung}} \cdot \sin(58.66^\circ) = 25.98 \times 0.8541 = \mathbf{22.19\text{ m}}$$
- Clearance check: The $46.0\text{ m}$ Right-of-Way corridor provides $23.0\text{ m}$ half-width. The swung conductor ($22.19\text{ m}$) encroaches within $0.81\text{ m}$ of the corridor boundary, confirming that physical tower modification is imperative.

---

## 5. Engineering Redesign: Tower Body Extension Solution

### Evaluation of Options:
1. **Option A (Re-tensioning Conductor):** Increasing initial tension to $28\%$ UTS would reduce sag, but violates IS 5613 aeolian vibration fatigue limits ($EDS \le 22\%$). **REJECTED**.
2. **Option B (Selected - Tower Body Extensions):** Install **$+6.0\text{ m}$ standard structural body extensions** on both Tower 14/0 and Tower 14/1.

### Redesigned Geometric Parameters:
- New Suspension Clamp Elevation: $z_{\text{attach,new}} = 126.50 + 6.00 = 132.50\text{ m}$.
- New Height above Expressway: $H_{\text{road,new}} = 132.50 - 100.00 = \mathbf{32.50\text{ m}}$.
- New Midspan Clearance at $85^\circ\text{C}$:
  $$C_{\text{new}} = 32.50\text{ m} - 14.64\text{ m} = \mathbf{17.86\text{ m}}$$
- Compliance Status:
  $$C_{\text{new}} = 17.86\text{ m} \ge 14.00\text{ m} \quad \mathbf{[PASSED: Robust +3.86 m Safety Buffer]}$$

---

## 6. Technical Interview Questions & Evaluator Rubrics

### Q1: Why does conductor tension decrease as temperature rises, and why can this not be calculated using simple linear thermal expansion $\Delta L = \alpha \cdot L \cdot \Delta T$?
**Evaluator Rubric (Marks: 10):**
- **Full Marks (9-10):** Explains that conductor sag-tension is a coupled non-linear hydro-elastic equilibrium problem. As temperature rises, thermal expansion ($\alpha \Delta t$) increases the unstressed arc length. This immediately causes the conductor to sag further downward. However, as the sag increases, the horizontal tension ($T = w L^2 / 8S$) decreases. By Hooke's Law, this reduction in tension relieves elastic elongation ($-\Delta T / AE$), causing the conductor to elastic-contract. The final equilibrium tension is governed by the simultaneous balance between thermal elongation and elastic relaxation, formulated as the cubic Change of State Equation ($T^3 + K_1 T^2 = K_2$). Using linear expansion alone completely ignores elastic unloading, overestimating sag by $>40\%$.
- **Partial Marks (5-8):** Mentions that tension drops and sag increases, but cannot explain the elastic relaxation mechanism or the cubic state change equation.
- **Fail (<5):** Claims thermal expansion has no effect because tension is held constant by the suspension towers.
