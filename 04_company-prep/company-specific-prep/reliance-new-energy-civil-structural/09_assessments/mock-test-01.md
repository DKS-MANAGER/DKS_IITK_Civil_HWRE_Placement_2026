# Mock Test 01: Core Civil & Structural Engineering Fundamentals

> **Time Allowed:** 60 Minutes | **Total Marks:** 50 Marks | **Negative Marking:** -0.50 for MCQs  
> **Syllabus:** Structural Mechanics, Truss Equilibrium, Steel Member Buckling, IS 456, Geotechnical Bearing Capacity `[PRACTICE]`.

---

## Section A: Multiple Choice Questions (2 Marks Each — 20 Marks)

1. In a statically determinate pin-jointed 3D space truss having $j$ joints, the minimum number of members $m$ required for complete internal stability is:  
   (A) $2j - 3$  
   (B) $3j - 6$  
   (C) $3j - 3$  
   (D) $j + 6$  

2. According to IS 802 (Part 1/Sec 2), the maximum allowable slenderness ratio $\lambda = L/r$ for corner leg members of a transmission tower is:  
   (A) 120  
   (B) 180  
   (C) 200  
   (D) 250  

3. In a single-angle diagonal web member connected to a tower leg by one leg only, the buckling capacity is reduced compared to concentric loading primarily due to:  
   (A) Residual stress from galvanizing  
   (B) Shear lag and end connection eccentricity  
   (C) Fatigue vibration  
   (D) Creep deformation  

4. When the groundwater table rises from deep below to the ground surface, the effective vertical stress in submerged granular soil:  
   (A) Remains unchanged  
   (B) Increases by $50\%$  
   (C) Decreases by approximately $50\%$ due to buoyant uplift  
   (D) Drops to zero  

5. The minimum grade of reinforced concrete recommended by IS 456 for structural foundations in severe marine/saline coastal environments is:  
   (A) M15  
   (B) M20  
   (C) M30  
   (D) M40  

6. For a foundation pad subjected to vertical load $P$ and moment $M$, the condition of zero tension (no detachment of base) across the entire footprint requires eccentricity $e = M/P$ to satisfy:  
   (A) $e \le B/2$  
   (B) $e \le B/4$  
   (C) $e \le B/6$  
   (D) $e \le B/8$  

7. Under IS 456, the maximum shear stress $\tau_{c,max}$ in concrete depends exclusively on:  
   (A) Percentage of tensile reinforcement $p_t$  
   (B) Grade of concrete $f_{ck}$  
   (C) Diameter of stirrup bars  
   (D) Clear cover  

8. For high-yield deformed bars (Fe 500D), the basic development length $L_d$ in tension according to IS 456 is:  
   (A) $\frac{\phi \sigma_s}{2 \tau_{bd}}$  
   (B) $\frac{\phi \sigma_s}{4 \tau_{bd}}$  
   (C) $\frac{\phi \sigma_s}{6 \tau_{bd}}$  
   (D) $\frac{\phi \sigma_s}{8 \tau_{bd}}$  

9. In structural steel bolted connections per IS 800 / IS 802, the standard hole diameter for a $20\text{ mm}$ diameter bolt is:  
   (A) $20.0\text{ mm}$  
   (B) $21.5\text{ mm}$  
   (C) $22.0\text{ mm}$  
   (D) $24.0\text{ mm}$  

10. The Terzaghi bearing capacity factor $N_\gamma$ is zero when the soil internal friction angle $\phi$ is:  
    (A) $0^\circ$  
    (B) $15^\circ$  
    (C) $30^\circ$  
    (D) $45^\circ$  

---

## Section B: Numerical & Calculation Problems (15 Marks Each — 30 Marks)

### Problem 11 (15 Marks)
A hot-rolled equal angle section ISA $100 \times 100 \times 10$ ($A_g = 19.03\text{ cm}^2$, $r_x = r_y = 3.05\text{ cm}$, $r_u = 3.87\text{ cm}$, $r_v = 1.95\text{ cm}$) of Grade E250 ($f_y = 250\text{ MPa}$) acts as a web diagonal bracing of length $L = 2.50\text{ m}$.
1. Determine the governing slenderness ratio $\lambda$. (3 Marks)
2. Check if it complies with the IS 802 slenderness limit for primary bracing ($\lambda \le 200$). (3 Marks)
3. If $C_c = 126$ and the angle is connected through one leg with eccentricity penalty, calculate allowable compressive stress $F_{cd}$. (5 Marks)
4. Calculate the maximum safe axial compressive capacity ($P_{cap}$) of the member. (4 Marks)

### Problem 12 (15 Marks)
A transmission tower footing of size $2.5\text{ m} \times 2.5\text{ m}$ carries a total downward vertical thrust $P = 750\text{ kN}$ and an overturning moment $M = 150\text{ kN}\cdot\text{m}$ at its base.
1. Calculate the eccentricity of loading $e$. (3 Marks)
2. Verify whether the base is free from tensile separation ($e \le B/6$). (4 Marks)
3. Calculate the maximum and minimum soil bearing pressures ($q_{max}$ and $q_{min}$). (5 Marks)
4. If allowable bearing capacity under wind is $180\text{ kPa}$, state whether the footing is structurally safe. (3 Marks)

---

## Complete Solutions & Answer Key

### Section A Answers:
1. **(B) $3j - 6$** — Internal determinacy of a 3D pin-jointed space truss.
2. **(A) 120** — IS 802 (Part 1/Sec 2) Clause 6.1 for corner leg members.
3. **(B) Shear lag and end connection eccentricity** — Bolting through one leg introduces out-of-plane bending and torsional warping.
4. **(C) Decreases by approx 50%** — Effective submerged density $\gamma' = \gamma_{sat} - \gamma_w \approx 19.5 - 9.81 = 9.69\text{ kN/m}^3 \approx 0.5 \gamma_{bulk}$.
5. **(C) M30** — IS 456 Table 5 minimum grade for severe coastal exposure.
6. **(C) $e \le B/6$** — Middle-third rule for rectangular footings.
7. **(B) Grade of concrete $f_{ck}$** — $\tau_{c,max} = 0.62 \sqrt{f_{ck}}$ per IS 456.
8. **(B) $\frac{\phi \sigma_s}{4 \tau_{bd}}$** — Standard IS 456 development length formulation.
9. **(C) $22.0\text{ mm}$** — Standard clearance is $2\text{ mm}$ for bolts between $16 - 24\text{ mm}$ dia per IS 800 Table 19.
10. **(A) $0^\circ$** — For pure cohesive clay ($\phi = 0$), $N_\gamma = 0$ and $N_c = 5.7$ ($5.14$).

### Section B Solutions:

#### Solution to Problem 11:
1. Single angle connected by one leg buckles about its minor principal axis $r_v = 1.95\text{ cm} = 19.5\text{ mm}$:
   $$\lambda = \frac{L}{r_v} = \frac{2,500\text{ mm}}{19.5\text{ mm}} = 128.21$$
2. Slenderness check: $\lambda = 128.21 \le 200$. **[PASSED]**
3. Since $\lambda = 128.21 > C_c = 126$, Euler buckling governs with eccentricity factor $0.70$:
   $$F_{cd} = \frac{\pi^2 E}{\lambda^2} \times 0.70 = \frac{\pi^2 \times 200,000}{(128.21)^2} \times 0.70 = \frac{1,973,920}{16,437.8} \times 0.70 = 120.08 \times 0.70 = 84.06\text{ MPa}$$
4. Axial Compressive Capacity:
   $$P_{cap} = F_{cd} \cdot A_g = 84.06\text{ N/mm}^2 \times 1,903\text{ mm}^2 = 159,966\text{ N} = 159.97\text{ kN}$$

#### Solution to Problem 12:
1. Eccentricity:
   $$e = \frac{M}{P} = \frac{150\text{ kN}\cdot\text{m}}{750\text{ kN}} = 0.20\text{ m}$$
2. Middle-third check:
   $$B/6 = \frac{2.50\text{ m}}{6} = 0.417\text{ m}$$
   Since $e = 0.20\text{ m} < 0.417\text{ m}$, the resultant lies well within the kern. No tension occurs. **[SAFE]**
3. Bearing Pressures:
   $$A = B^2 = 2.5 \times 2.5 = 6.25\text{ m}^2$$
   $$q_{max} = \frac{P}{A} \left(1 + \frac{6e}{B}\right) = \frac{750}{6.25} \left(1 + \frac{6 \times 0.20}{2.5}\right) = 120.0 \times (1 + 0.48) = 177.60\text{ kPa}$$
   $$q_{min} = \frac{P}{A} \left(1 - \frac{6e}{B}\right) = 120.0 \times (1 - 0.48) = 62.40\text{ kPa}$$
4. Structural Safety:
   $q_{max} = 177.60\text{ kPa} \le SBC_{wind} = 180.0\text{ kPa}$ **[SAFE WITH 1.3% MARGIN]**.
