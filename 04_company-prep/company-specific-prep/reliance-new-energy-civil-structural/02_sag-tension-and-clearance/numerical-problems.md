# Worked Numerical Problems: Sag, Tension & Clearances

> **Scope:** Fully solved, step-by-step engineering calculations covering all 6 mandatory sag-tension scenarios per IS 5613, CEA regulations, and catenary mechanics `[PRACTICE]` `[STANDARD]`.

---

## Problem 1: Conductor Sag & Clearances on Level Ground

### Problem Statement
A $400\text{ kV}$ overhead line uses **ACSR Moose** conductor over a level span of $L = 400\text{ m}$.
- Conductor parameters: Overall diameter $d = 31.77\text{ mm}$, unit weight $w_c = 2.004\text{ kg/m} = 19.66\text{ N/m}$, Rated UTS $= 161.2\text{ kN}$.
- Initial horizontal tension at stringing ($20^\circ\text{C}$, still air) is limited to $22\%$ of UTS.
- At maximum operating temperature ($75^\circ\text{C}$, still air), conductor tension reduces to $22.5\text{ kN}$.
- Tower suspension attachment height at cross-arm $= 35.0\text{ m}$ above ground.
**Calculate:**
1. Conductor sag at $20^\circ\text{C}$ (stringing).
2. Maximum conductor sag at $75^\circ\text{C}$.
3. Net ground clearance at $75^\circ\text{C}$ and verify compliance against CEA Reg. 58 ($8.84\text{ m}$).

### Step-by-Step Solution

#### Step 1: Conductor Tension and Sag at 20°C
- Horizontal tension $T_0 = 0.22 \times 161.2\text{ kN} = 35.464\text{ kN} = 35,464\text{ N}$.
- Using parabolic approximation:
  $$S_{20} = \frac{w_c L^2}{8 T_0} = \frac{19.66 \times (400)^2}{8 \times 35,464} = \frac{3,145,600}{283,712} = 11.087\text{ m}$$

#### Step 2: Maximum Sag at 75°C
- Hot tension $T_{75} = 22.5\text{ kN} = 22,500\text{ N}$.
  $$S_{75} = \frac{w_c L^2}{8 T_{75}} = \frac{19.66 \times (400)^2}{8 \times 22,500} = \frac{3,145,600}{180,000} = 17.476\text{ m}$$

#### Step 3: Conductor Ground Clearance Verification
- Conductor attachment height $H = 35.0\text{ m}$.
- Conductor lowest point above ground:
  $$h_{ground} = H - S_{75} = 35.000\text{ m} - 17.476\text{ m} = 17.524\text{ m}$$
- Compare with CEA Regulation 58 requirement for 400 kV lines ($8.84\text{ m}$):
  $$h_{ground} = 17.524\text{ m} > 8.840\text{ m} \quad \text{[COMPLIANT with 8.684 m margin]}$$

---

## Problem 2: Ruling Span Determination

### Problem Statement
A transmission line section between two anchor tension towers comprises four consecutive spans:
- Span 1: $L_1 = 320\text{ m}$
- Span 2: $L_2 = 420\text{ m}$
- Span 3: $L_3 = 480\text{ m}$
- Span 4: $L_4 = 360\text{ m}$
**Calculate the Ruling Span ($L_r$)** for this tension section.

### Step-by-Step Solution
$$\sum L_i = 320 + 420 + 480 + 360 = 1,580\text{ m}$$
$$\sum L_i^3 = (320)^3 + (420)^3 + (480)^3 + (360)^3 = 32,768,000 + 74,088,000 + 110,592,000 + 46,656,000 = 264,104,000\text{ m}^3$$
$$L_r = \sqrt{\frac{\sum L_i^3}{\sum L_i}} = \sqrt{\frac{264,104,000}{1,580}} = \sqrt{167,154.43} = 408.85\text{ m}$$
- **Engineering Conclusion:** Stringing charts calculated for $L_r = 409\text{ m}$ will govern the uniform tensioning of this entire line section.

---

## Problem 3: Conductor Wind Blowout & Swing Angle

### Problem Statement
For the same ACSR Moose conductor ($d = 31.77\text{ mm}, w_c = 19.66\text{ N/m}$), design transverse wind pressure is $P_d = 580\text{ N/m}^2$. Wind drag coefficient $C_d = 1.00$.
**Calculate:**
1. Transverse wind force per meter of conductor.
2. Resultant unit load on conductor.
3. Wind swing (blowout) angle $\theta$.

### Step-by-Step Solution
1. Transverse wind force:
   $$w_h = P_d \cdot d = 580\text{ N/m}^2 \times (0.03177\text{ m}) = 18.427\text{ N/m}$$
2. Resultant unit load:
   $$w_r = \sqrt{w_v^2 + w_h^2} = \sqrt{(19.66)^2 + (18.427)^2} = \sqrt{386.516 + 339.554} = \sqrt{726.07} = 26.946\text{ N/m}$$
3. Conductor swing angle:
   $$\theta = \arctan\left(\frac{w_h}{w_v}\right) = \arctan\left(\frac{18.427}{19.66}\right) = \arctan(0.9373) = 43.15^\circ$$
- **Engineering Check:** At $\theta = 43.15^\circ$, electrical clearance to tower steel must satisfy CEA requirement ($3.05\text{ m}$ for 400 kV).

---

## Problem 4: Tension Variation with Temperature (Cubic Change of State Equation)

### Problem Statement
An overhead conductor has span $L = 350\text{ m}$, area $A = 500\text{ mm}^2$, modulus $E = 70,000\text{ N/mm}^2$, coefficient of thermal expansion $\alpha = 19.0 \times 10^{-6}/^\circ\text{C}$, and weight $w = 16.0\text{ N/m}$.
- Condition 1 (Cold Stringing): $t_1 = 15^\circ\text{C}$, still air ($w_1 = 16.0\text{ N/m}$), tension $T_1 = 30,000\text{ N}$.
- Condition 2 (Maximum Operating Heat): $t_2 = 80^\circ\text{C}$, still air ($w_2 = 16.0\text{ N/m}$).
**Derive the cubic Change of State Equation and find the exact tension $T_2$ and hot sag $S_2$.**

### Step-by-Step Solution
1. **Governing Cubic State Equation:**
   $$T_2^2 \left[T_2 + \alpha (t_2 - t_1) A E + \frac{w_1^2 L^2 A E}{24 T_1^2} - T_1\right] = \frac{w_2^2 L^2 A E}{24}$$

2. **Evaluate Constant Terms:**
   - $\Delta t = 80 - 15 = 65^\circ\text{C}$.
   - $A E = 500 \times 70,000 = 35,000,000\text{ N} = 3.5 \times 10^7\text{ N}$.
   - Thermal term:
     $$\alpha \Delta t A E = (19.0 \times 10^{-6}) \times 65 \times 3.5 \times 10^7 = 43,225\text{ N}$$
   - Geometric constant:
     $$C = \frac{w^2 L^2 A E}{24} = \frac{(16.0)^2 \times (350)^2 \times 3.5 \times 10^7}{24} = \frac{256 \times 122,500 \times 3.5 \times 10^7}{24} = 4.57333 \times 10^{13}\text{ N}^3$$
   - Elastic sag term for State 1:
     $$\frac{C}{T_1^2} = \frac{4.57333 \times 10^{13}}{(30,000)^2} = \frac{4.57333 \times 10^{13}}{9.0 \times 10^8} = 50,815\text{ N}$$
   - Linear bracket constant $K$:
     $$K = \alpha \Delta t A E + \frac{C}{T_1^2} - T_1 = 43,225 + 50,815 - 30,000 = 64,040\text{ N}$$

3. **Formulated Polynomial:**
   $$T_2^3 + 64,040 T_2^2 - 4.57333 \times 10^{13} = 0$$

4. **Numerical Root Extraction:**
   - For $T_2 = 23,000\text{ N}$:
     $$f(23,000) = (2.3 \times 10^4)^3 + 64,040(2.3 \times 10^4)^2 - 4.57333 \times 10^{13} = 1.2167 \times 10^{13} + 3.3877 \times 10^{13} - 4.57333 \times 10^{13} = +3.11 \times 10^{11} > 0$$
   - For $T_2 = 22,950\text{ N}$:
     $$f(22,950) = 1.2088 \times 10^{13} + 3.3730 \times 10^{13} - 4.57333 \times 10^{13} = +8.47 \times 10^{10}$$
   - Exact root: $T_2 = 22,925\text{ N} = 22.925\text{ kN}$.

5. **Maximum Hot Sag at 80°C:**
   $$S_2 = \frac{w L^2}{8 T_2} = \frac{16.0 \times (350)^2}{8 \times 22,925} = \frac{1,960,000}{183,400} = 10.687\text{ m}$$
   - Initial sag at $15^\circ\text{C}$: $S_1 = \frac{1,960,000}{8 \times 30,000} = 8.167\text{ m}$.
   - Increase in sag due to thermal expansion: $\Delta S = 10.687 - 8.167 = 2.520\text{ m}$.

---

## Problem 5: Conductor Sag on Steep Unequal Support Elevations (Hillside Span)

### Problem Statement
A $400\text{ kV}$ line spans across a steep valley:
- Horizontal span: $L = 450\text{ m}$.
- Vertical difference in support heights: $h = 60.0\text{ m}$ (Support B is higher than Support A).
- Conductor unit weight: $w = 20.0\text{ N/m}$.
- Minimum horizontal tension at cold temperature: $T_0 = 35.0\text{ kN} = 35,000\text{ N}$.
**Determine:**
1. Horizontal distance from Support A to the lowest conductor point ($x_1$).
2. Whether insulator uplift occurs at Support A.
3. Conductor sag relative to both supports ($S_1$ and $S_2$).

### Step-by-Step Solution
1. **Distance to Conductor Lowest Point ($x_1$):**
   $$x_1 = \frac{L}{2} - \frac{T_0 h}{w L} = \frac{450}{2} - \frac{35,000 \times 60.0}{20.0 \times 450} = 225.0 - \frac{2,100,000}{9,000} = 225.0 - 233.33 = -8.33\text{ m}$$
2. **Uplift Assessment:**
   - Because $x_1 = -8.33\text{ m} < 0$, the lowest point of the imaginary catenary curve lies **behind Support A**.
   - Conductor slopes upwards at Support A, producing a **net upward vertical tension component** (insulator string will be pulled upward into the cross-arm).
   - **Engineering Remediation:** Install counterweights on the suspension string, use inverted tension strain insulators, or increase tower height at Support A.
3. **Conductor Geometry Relative to Support B:**
   $$x_2 = L - x_1 = 450 - (-8.33) = 458.33\text{ m}$$
   $$S_2 = \frac{w x_2^2}{2 T_0} = \frac{20.0 \times (458.33)^2}{2 \times 35,000} = \frac{20.0 \times 210,066}{70,000} = 60.02\text{ m}$$

---

## Problem 6: Differential Sensitivity Analysis ($\partial S / \partial t$ and $\partial S / \partial L$)

### Problem Statement
For a standard $400\text{ m}$ span conductor with $w = 19.66\text{ N/m}$, $T = 30,000\text{ N}$, $A = 597\text{ mm}^2$, $E = 68,600\text{ N/mm}^2$, $\alpha = 19.3 \times 10^{-6}/^\circ\text{C}$, derive and compute:
1. Sag sensitivity to temperature changes ($\frac{\partial S}{\partial t}$ in $\text{cm}/^\circ\text{C}$).
2. Sag sensitivity to span variation ($\frac{\partial S}{\partial L}$ in $\text{cm}/\text{m}$).

### Step-by-Step Solution
1. **Temperature Sensitivity Formulation:**
   Differentiating the parabolic state equation with respect to temperature $t$:
   $$\frac{\partial S}{\partial t} \approx \frac{3}{8} \frac{\alpha L^2}{S} \cdot \frac{1}{1 + \frac{12 T^3}{w^2 L^2 A E}}$$
   - Current sag: $S = \frac{w L^2}{8 T} = \frac{19.66 \times (400)^2}{8 \times 30,000} = 13.107\text{ m}$.
   - Denominator stiffness ratio:
     $$K_e = \frac{12 T^3}{w^2 L^2 A E} = \frac{12 \times (30,000)^3}{(19.66)^2 \times (400)^2 \times 597 \times 68,600} = \frac{3.24 \times 10^{14}}{386.52 \times 160,000 \times 40,954,200} = \frac{3.24 \times 10^{14}}{2.5328 \times 10^{15}} = 0.1279$$
   - Evaluate derivative:
     $$\frac{\partial S}{\partial t} = \frac{3}{8} \frac{(19.3 \times 10^{-6}) \times 160,000}{13.107} \times \frac{1}{1 + 0.1279} = \frac{1.158}{13.107 \times 1.1279} = \frac{1.158}{14.783} = 0.0783\text{ m}/^\circ\text{C} = 7.83\text{ cm}/^\circ\text{C}$$
   - **Engineering Interpretation:** For every $10^\circ\text{C}$ rise in operating temperature, conductor sag increases by **$78.3\text{ cm}$**.

2. **Span Sensitivity Formulation:**
   Differentiating $S = \frac{w L^2}{8 T}$ with respect to $L$:
   $$\frac{\partial S}{\partial L} = \frac{2 w L}{8 T} = \frac{2 S}{L} = \frac{2 \times 13.107\text{ m}}{400\text{ m}} = 0.0655\text{ m}/\text{m} = 6.55\text{ cm}/\text{m}$$
   - **Engineering Interpretation:** An increase of $10\text{ m}$ in tower spotting span increases mid-span sag by **$65.5\text{ cm}$**.
