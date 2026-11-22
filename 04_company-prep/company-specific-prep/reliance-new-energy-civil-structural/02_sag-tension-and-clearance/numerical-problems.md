# Worked Numerical Problems: Sag-Tension, Clearances & Uplift Mechanics

> **Scope:** Rigorous step-by-step engineering calculations covering all major transmission sag-tension design scenarios per IS 5613, IS 802, and IEC 60826 `[PRACTICE]` `[STANDARD]`.

---

## Problem 1: Catenary vs. Parabolic Formulation on a Long River Crossing

### Problem Statement
A $400\text{ kV}$ river crossing span has a horizontal distance of $L = 900.0\text{ m}$ between equal-elevation anchor towers. The conductor used is ACSR "Bersimis" with:
- Conductor weight: $w = 21.40\text{ N/m}$
- Ultimate Tensile Strength: $\text{UTS} = 178.0\text{ kN}$
- Design horizontal tension at stringing: $T_0 = 39.16\text{ kN} = 39,160.0\text{ N}$ (22% UTS)

Calculate:
1. Catenary parameter $c$.
2. Exact catenary sag $S_{\text{catenary}}$ and parabolic sag $S_{\text{parabolic}}$.
3. Percentage truncation error of the parabolic approximation.
4. Total arc length of conductor $\mathcal{L}$ by both methods.
5. Maximum tension at the suspension clamps.

### Detailed Solution:
1. **Catenary Parameter ($c$):**
   $$c = \frac{T_0}{w} = \frac{39,160.0\text{ N}}{21.40\text{ N/m}} = \mathbf{1,829.91\text{ m}}$$

2. **Mid-Span Sag Calculations:**
   - **Exact Catenary Sag:**
     $$u = \frac{L}{2c} = \frac{900.0}{2 \times 1,829.91} = \frac{900.0}{3,659.81} = 0.245914$$
     $$\cosh(0.245914) = 1.030389$$
     $$S_{\text{catenary}} = c [\cosh(u) - 1] = 1,829.91 \times (1.030389 - 1) = 1,829.91 \times 0.030389 = \mathbf{55.610\text{ m}}$$

   - **Parabolic Approximation:**
     $$S_{\text{parabolic}} = \frac{w L^2}{8 T_0} = \frac{21.40 \times (900.0)^2}{8 \times 39,160.0} = \frac{17,334,000}{313,280} = \mathbf{55.331\text{ m}}$$

3. **Truncation Error:**
   $$\Delta S = S_{\text{catenary}} - S_{\text{parabolic}} = 55.610 - 55.331 = \mathbf{0.279\text{ m}}$$
   $$\epsilon = \frac{0.279}{55.610} \times 100\% = \mathbf{0.502\%}$$
   *Engineering Insight:* A $27.9\text{ cm}$ sag underestimation in a river crossing can breach statutory navigational clearance standards. Exact catenary formulation is strictly mandatory for $L > 500\text{ m}$.

4. **Conductor Arc Length ($\mathcal{L}$):**
   - **Exact Catenary:**
     $$\sinh(0.245914) = 0.248393$$
     $$\mathcal{L} = 2 c \sinh(u) = 2 \times 1,829.91 \times 0.248393 = \mathbf{909.06\text{ m}}$$
   - **Parabolic Formula:**
     $$\mathcal{L} \approx L + \frac{8 S^2}{3 L} = 900.0 + \frac{8 \times (55.331)^2}{3 \times 900.0} = 900.0 + \frac{24,492.2}{2,700} = 900.0 + 9.071 = \mathbf{909.07\text{ m}}$$

5. **Maximum Conductor Tension at Cross-Arm:**
   $$T_{\max} = T_0 + w S_{\text{catenary}} = 39,160.0 + (21.40 \times 55.610) = 39,160.0 + 1,190.1 = \mathbf{40,350.1\text{ N}} = \mathbf{40.35\text{ kN}}$$
   $$\frac{T_{\max}}{\text{UTS}} = \frac{40.35}{178.0} = 22.67\% \quad [\le 50\% \text{ UTS, SAFE}]$$

---

## Problem 2: Complete Change of State Solution under Cold Wind Load

### Problem Statement
A $220\text{ kV}$ line with ACSR "Panther" conductor has a span of $L = 350.0\text{ m}$.
- Conductor properties: $d = 21.00\text{ mm}$, $A = 261.5\text{ mm}^2$, $w = 9.54\text{ N/m}$, $\text{UTS} = 89.8\text{ kN}$, $E = 78.5\text{ kN/mm}^2$, $\alpha = 17.8 \times 10^{-6}/^\circ\text{C}$.
- **Initial State 1 (Cold Wind Loading):**
  - Ambient Temperature: $t_1 = 0^\circ\text{C}$
  - Design Wind Pressure: $P_w = 600\text{ N/m}^2$
  - Conductor Tension: $T_1 = 35\% \text{ UTS} = 31,430.0\text{ N}$
- **Final State 2 (Summer Maximum Operating Condition):**
  - Ambient + Solar Operating Temperature: $t_2 = 75^\circ\text{C}$
  - Wind Pressure: $P_w = 0$ (Still air)

Find:
1. Resultant load per meter $w_1$ under State 1.
2. Final tension $T_2$ at $75^\circ\text{C}$.
3. Final sag $S_2$ at $75^\circ\text{C}$.

### Detailed Solution:
1. **State 1 Load Analysis ($0^\circ\text{C}$ + Wind):**
   - Vertical self-weight: $w_v = 9.54\text{ N/m}$
   - Transverse wind force: $w_h = P_w \cdot d = 600 \times 0.021 = 12.60\text{ N/m}$
   - Resultant unit weight:
     $$w_1 = \sqrt{w_v^2 + w_h^2} = \sqrt{(9.54)^2 + (12.60)^2} = \sqrt{91.01 + 158.76} = \sqrt{249.77} = \mathbf{15.804\text{ N/m}}$$

2. **State 2 Load Analysis ($75^\circ\text{C}$, Still Air):**
   - $w_2 = w_v = \mathbf{9.54\text{ N/m}}$
   - $\Delta t = t_2 - t_1 = 75 - 0 = +75^\circ\text{C}$

3. **Elastic & Geometric Constants:**
   - $A E = 261.5 \times 10^{-6} \times 78.5 \times 10^9 = 20,527,750\text{ N}$
   - Constant term:
     $$\frac{L^2 A E}{24} = \frac{(350.0)^2 \times 20,527,750}{24} = \frac{122,500 \times 20,527,750}{24} = 1.04778 \times 10^{11}\text{ N}\cdot\text{m}^2$$

4. **Change of State Coefficients:**
   $$\frac{w_1^2 L^2 A E}{24 T_1^2} = \frac{(15.804)^2 \times 1.04778 \times 10^{11}}{(31,430)^2} = \frac{249.77 \times 1.04778 \times 10^{11}}{9.8784 \times 10^8} = 26,492\text{ N}$$
   $$\alpha \Delta t A E = (17.8 \times 10^{-6}) \times 75 \times 20,527,750 = 27,404\text{ N}$$
   $$K_1 = 26,492 + 27,404 - 31,430 = \mathbf{22,466\text{ N}}$$
   $$K_2 = \frac{w_2^2 L^2 A E}{24} = (9.54)^2 \times 1.04778 \times 10^{11} = 91.01 \times 1.04778 \times 10^{11} = \mathbf{9.5358 \times 10^{12}\text{ N}^3}$$

5. **Solving Cubic Equation:**
   $$f(T_2) = T_2^3 + 22,466 T_2^2 - 9.5358 \times 10^{12} = 0$$
   - Newton-Raphson iteration converges to: **$T_2 = 15,750\text{ N}$**

6. **Final Sag at $75^\circ\text{C}$:**
   $$S_2 = \frac{w_2 L^2}{8 T_2} = \frac{9.54 \times (350.0)^2}{8 \times 15,750} = \frac{1,168,650}{126,000} = \mathbf{9.275\text{ m}}$$

---

## Problem 3: Hillside Span & Insulator Uplift Investigation

### Problem Statement
A $400\text{ kV}$ transmission line traverses mountainous terrain. Towers 42 and 43 have a horizontal span of $L = 380.0\text{ m}$.
- Tower 42 base elevation = $410.00\text{ m}$ (Tower height to cross-arm = $25.0\text{ m}$)
- Tower 43 base elevation = $475.00\text{ m}$ (Tower height to cross-arm = $25.0\text{ m}$)
- Elevation difference of supports: $h = 475.00 - 410.00 = 65.00\text{ m}$
- Conductor: ACSR "Moose" ($w = 19.64\text{ N/m}$)
- Under minimum winter temperature ($0^\circ\text{C}$, still air), conductor tension rises to $T_0 = 42,000.0\text{ N}$.

Investigate:
1. Location of the catenary vertex ($x_1$).
2. Whether insulator uplift occurs at Tower 42.
3. Vertical reaction force exerted on Tower 42.
4. Sizing of counterweights required if suspension string is retained.

### Detailed Solution:
1. **Vertex Distance from Lower Support (Tower 42):**
   $$x_1 = \frac{L}{2} - \frac{T_0 h}{w L}$$
   $$\frac{T_0 h}{w L} = \frac{42,000.0 \times 65.00}{19.64 \times 380.0} = \frac{2,730,000}{7,463.2} = \mathbf{365.79\text{ m}}$$
   $$x_1 = \frac{380.0}{2} - 365.79 = 190.00 - 365.79 = \mathbf{-175.79\text{ m}}$$

2. **Uplift Assessment:**
   Since $x_1 = -175.79\text{ m} < 0$, the vertex lies $175.79\text{ m}$ **behind Tower 42**!
   **Result:** **Severe Uplift Occurs at Tower 42.** The conductor exerts a continuous upward vertical pull.

3. **Vertical Reaction at Tower 42:**
   The vertical weight span $L_{v, 42} = x_1 = -175.79\text{ m}$.
   $$V_{\text{conductor}} = w \cdot x_1 = 19.64 \times (-175.79) = \mathbf{-3,452.5\text{ N} \text{ (Upward)}}$$
   For a twin bundle ($2$ conductors per phase):
   $$V_{\text{phase}} = 2 \times (-3452.5) = \mathbf{-6,905.0\text{ N} \text{ (Upward)}}$$

4. **Counterweight Sizing:**
   Downward dead weight of suspension insulator string and hardware = $W_{\text{string}} = 2,800.0\text{ N}$.
   Net upward force on the insulator string:
   $$F_{\text{net, uplift}} = 6,905.0 - 2,800.0 = 4,105.0\text{ N}$$
   To ensure stability with a Factor of Safety of $1.5$:
   $$W_{\text{counterweight}} = 1.5 \times 4,105.0 = \mathbf{6,157.5\text{ N}} \approx \mathbf{628\text{ kg}}$$
   *Practical Decision:* Rather than hanging a heavy $628\text{ kg}$ counterweight assembly that might swing violently in turbulent wind, the engineering recommendation is to convert Tower 42 into a **Tension Strain Tower** with dead-end insulator strings.

---

## Problem 4: Conductor Blowout Swing Angle & Clearance to Tower Body

### Problem Statement
A $400\text{ kV}$ suspension tower carries twin ACSR Moose conductors with a wind span of $L_w = 400.0\text{ m}$ and weight span of $L_v = 360.0\text{ m}$.
- Design wind pressure: $P_w = 950.0\text{ N/m}^2$
- Conductor diameter: $d = 31.77\text{ mm}$, conductor weight: $w_c = 19.64\text{ N/m}$
- Insulator string length: $L_i = 3.65\text{ m}$, string weight: $W_i = 2,400.0\text{ N}$, string wind area: $A_i = 0.45\text{ m}^2$
- Insulator drag coefficient: $C_{d,i} = 1.2$
- Conductor drag coefficient: $C_{d,c} = 1.0$

Calculate:
1. Total transverse wind load on conductors and insulator string.
2. Insulator string swing angle $\theta_{\text{swing}}$.
3. Minimum required electrical clearance to earthed steel tower body per IS 5613 ($2.80\text{ m}$ under switching surge).
4. Whether the clearance is met if the tower body clearance at rest is $4.50\text{ m}$.

### Detailed Solution:
1. **Load Computations:**
   - Transverse wind on twin conductor bundle:
     $$F_{w,\text{cond}} = 2 \times [P_w \cdot d \cdot C_{d,c} \cdot L_w] = 2 \times [950.0 \times 0.03177 \times 1.0 \times 400.0] = 2 \times 12,072.6 = \mathbf{24,145.2\text{ N}}$$
   - Transverse wind on insulator string:
     $$F_{w,\text{ins}} = P_w \cdot A_i \cdot C_{d,i} = 950.0 \times 0.45 \times 1.2 = \mathbf{513.0\text{ N}}$$
   - Total vertical gravity load at cross-arm tip:
     $$W_{\text{total}} = 2 \times (w_c \cdot L_v) + W_i = 2 \times (19.64 \times 360.0) + 2,400.0 = 14,140.8 + 2,400.0 = \mathbf{16,540.8\text{ N}}$$

2. **Insulator String Swing Angle:**
   The effective transverse force acting on the suspension clamp (taking half wind on the string):
   $$F_{\text{trans, eff}} = F_{w,\text{cond}} + 0.5 F_{w,\text{ins}} = 24,145.2 + 256.5 = \mathbf{24,401.7\text{ N}}$$
   $$\tan\theta_{\text{swing}} = \frac{F_{\text{trans, eff}}}{W_{\text{total}}} = \frac{24,401.7}{16,540.8} = 1.4752$$
   $$\theta_{\text{swing}} = \arctan(1.4752) = \mathbf{55.87^\circ}$$

3. **Horizontal Displacement of Suspension Clamp:**
   $$\Delta x_{\text{clamp}} = L_i \sin\theta_{\text{swing}} = 3.65 \times \sin(55.87^\circ) = 3.65 \times 0.8277 = \mathbf{3.021\text{ m}}$$

4. **Clearance to Tower Body Steel Check:**
   - Nominal clearance at rest = $4.50\text{ m}$
   - Remaining air clearance under design wind swing = $4.50 - 3.021 = \mathbf{1.479\text{ m}}$
   - Required clearance under switching surge (IS 5613) = $2.80\text{ m}$
   - **Evaluation:** **FAILED ($1.479\text{ m} < 2.80\text{ m}$).** The clearance is insufficient and electrical flashover will occur!
   - **Mitigation:**
     1. Adopt a "V-string" suspension assembly which restrains swing to $\le 5^\circ - 10^\circ$.
     2. Extend cross-arm length by $1.40\text{ m}$.
     3. Increase vertical weight span by raising adjacent structures or lowering this tower.
