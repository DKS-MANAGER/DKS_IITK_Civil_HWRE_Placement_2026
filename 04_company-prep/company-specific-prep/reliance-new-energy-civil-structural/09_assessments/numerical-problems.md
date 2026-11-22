# Comprehensive Assessment Numerical Problems: Structural, Geotechnical & Catenary Mechanics

> **Scope:** GATE/PSU-level multi-step engineering numerical problems covering space truss equilibrium, tower leg reactions, steel angle buckling, foundation sizing, catenary clearances, and pile group uplift with complete algebraic derivations, clear numerical substitutions, intermediate steps, units, and common candidate pitfall analysis `[PRACTICE]` `[STANDARD]`.

---

## Problem 1: Tower Leg Reaction & Uplift Derivation

### Problem Statement
A $400\text{ kV}$ double-circuit tangent tower has the following characteristics:
- Total tower height to top cross-arm: $H = 48.0\text{ m}$.
- Base footing width: $B = 9.0\text{ m}$ (square base).
- Total vertical dead weight of tower steel + conductors + insulators: $W = 360.0\text{ kN}$.
- Total transverse horizontal wind force acting on conductors, insulators, and tower body: $V_{\text{transverse}} = 220.0\text{ kN}$, acting at an effective centroid height $z_w = 28.0\text{ m}$ above foundation top.

**Calculate:**
1. Total overturning moment at base ($M_{\text{OT}}$).
2. Maximum downward leg compression force ($P_{\text{comp}}$).
3. Maximum net upward leg uplift force ($P_{\text{uplift}}$).
4. Candidate Pitfall Analysis.

### Detailed Solution:
1. **Overturning Moment ($M_{\text{OT}}$):**
   $$M_{\text{OT}} = V_{\text{transverse}} \times z_w = 220.0\text{ kN} \times 28.0\text{ m} = \mathbf{6,160.0\text{ kN}\cdot\text{m}}$$

2. **Push-Pull Couple on Corner Legs:**
   Under transverse wind, the two leeward legs resist compression and the two windward legs resist uplift. The lever arm between leg pairs is base width $B = 9.0\text{ m}$.
   $$F_{\text{couple}} = \frac{M_{\text{OT}}}{2 \cdot B} = \frac{6,160.0}{2 \times 9.0} = \frac{6,160.0}{18.0} = \mathbf{342.22\text{ kN}}$$

3. **Dead Weight per Leg:**
   $$W_{\text{leg}} = \frac{W}{4} = \frac{360.0\text{ kN}}{4} = \mathbf{90.00\text{ kN} \quad (\text{acting downwards})}$$

4. **Maximum Leg Compression (Leeward Leg):**
   $$P_{\text{comp}} = W_{\text{leg}} + F_{\text{couple}} = 90.00 + 342.22 = \mathbf{+432.22\text{ kN} \quad (\text{Downward Thrust})}$$

5. **Maximum Leg Uplift (Windward Leg):**
   $$P_{\text{uplift}} = -W_{\text{leg}} + F_{\text{couple}} = -90.00 + 342.22 = \mathbf{-252.22\text{ kN} \quad (\text{Net Uplift / Tension})}$$

### Candidate Pitfall Analysis:
- *Pitfall 1:* Forgetting to divide by $2B$ and dividing by $B$ instead. For a square 4-legged tower, two legs resist the overturning couple simultaneously, so the resistance is $2 \times (P \times B/2) = P \times B$ per side, meaning $F = M / (2B)$.
- *Pitfall 2:* Adding dead weight to uplift. Dead weight *counteracts* uplift. Uplift is $F_{\text{couple}} - W_{\text{dead}}$.

---

## Problem 2: Conductor Catenary vs. Parabolic Sag & River-Crossing Clearance

### Problem Statement
A $400\text{ kV}$ river crossing has a span of $L = 900.0\text{ m}$.
- Conductor: Quad bundle ACSR Moose, resultant weight $w = 20.0\text{ N/m}$ per sub-conductor.
- Horizontal tension $T_0 = 45.0\text{ kN} = 45,000\text{ N}$.
- Conductor attachment elevation on both river banks $= 65.00\text{ m}$ above High Flood Level (HFL).
- Statutory minimum clearance above river navigation HFL per CEA Regulation 61 is $18.00\text{ m}$.

**Calculate:**
1. Conductor sag using exact catenary formulation ($S_{\text{cat}}$).
2. Conductor sag using parabolic approximation ($S_{\text{par}}$).
3. The percentage discrepancy between catenary and parabolic formulas.
4. River navigation clearance and compliance verification.

### Detailed Solution:
1. **Catenary Parameter ($c$):**
   $$c = \frac{T_0}{w} = \frac{45,000\text{ N}}{20.0\text{ N/m}} = \mathbf{2,250.0\text{ m}}$$

2. **Exact Catenary Sag:**
   $$u = \frac{L}{2c} = \frac{900.0}{2 \times 2,250.0} = 0.2000$$
   $$\cosh(0.2000) = 1.020067$$
   $$S_{\text{cat}} = c [\cosh(u) - 1] = 2,250.0 \times (1.020067 - 1) = 2,250.0 \times 0.020067 = \mathbf{45.15\text{ m}}$$

3. **Parabolic Approximation:**
   $$S_{\text{par}} = \frac{w L^2}{8 T_0} = \frac{20.0 \times (900.0)^2}{8 \times 45,000} = \frac{16,200,000}{360,000} = \mathbf{45.00\text{ m}}$$

4. **Discrepancy Evaluation:**
   $$\Delta S = 45.15 - 45.00 = 0.15\text{ m} \implies \% \text{ Error} = \frac{0.15}{45.15} \times 100 = \mathbf{0.33\%}$$

5. **Clearance Verification above HFL:**
   $$h_{\text{clear}} = 65.00\text{ m} - S_{\text{cat}} = 65.00 - 45.15 = \mathbf{19.85\text{ m}}$$
   Compare with CEA Regulation 61 ($18.00\text{ m}$):
   $$h_{\text{clear}} = 19.85\text{ m} > 18.00\text{ m} \quad [\mathbf{COMPLIANT, MARGIN = +1.85\text{ m}}]$$

---

## Problem 3: Equal Angle Strut Compressive Capacity per IS 802

### Problem Statement
A corner leg member of a $765\text{ kV}$ tower is composed of ISA $200 \times 200 \times 16\text{ mm}$ ($A = 61.8\text{ cm}^2 = 6,180\text{ mm}^2$, $r_{xx} = r_{yy} = 61.2\text{ mm}$, $r_{vv} = 39.1\text{ mm}$) of Grade E350 steel ($f_y = 350\text{ MPa}$, $E = 200,000\text{ MPa}$).
- Unsupported length between panel joints: $L = 3.60\text{ m} = 3,600\text{ mm}$.
- Member is connected on both legs at panel points (concentric leg behavior, buckling governed by $r_{xx}$).

**Determine:**
1. Slenderness ratio $\lambda$ and verify IS 802 leg limit ($\lambda \le 120$).
2. Transition slenderness $C_c$.
3. Allowable compressive stress $F_{cr}$ and compressive capacity $P_{\text{cap}}$.

### Detailed Solution:
1. **Slenderness Ratio:**
   $$\lambda = \frac{L}{r_{xx}} = \frac{3,600\text{ mm}}{61.2\text{ mm}} = \mathbf{58.82}$$
   Check against IS 802 limit for leg members: $\lambda = 58.82 \le 120$ **[PASSED]**.

2. **Transition Slenderness ($C_c$):**
   $$C_c = \pi \sqrt{\frac{2 E}{f_y}} = \pi \sqrt{\frac{2 \times 200,000}{350}} = \pi \sqrt{1142.86} = \pi \times 33.806 = \mathbf{106.21}$$

3. **Allowable Compressive Stress ($F_{cr}$):**
   Because $\lambda = 58.82 < C_c = 106.21$, inelastic buckling governs:
   $$F_{cr} = \left[1 - 0.5 \left(\frac{\lambda}{C_c}\right)^2\right] \cdot f_y = \left[1 - 0.5 \left(\frac{58.82}{106.21}\right)^2\right] \times 350$$
   $$\frac{58.82}{106.21} = 0.5538 \implies (0.5538)^2 = 0.3067$$
   $$F_{cr} = [1 - 0.5(0.3067)] \times 350 = [1 - 0.1534] \times 350 = 0.8466 \times 350 = \mathbf{296.31\text{ MPa}}$$

4. **Compressive Load Capacity:**
   $$P_{\text{cap}} = F_{cr} \cdot A = 296.31\text{ N/mm}^2 \times 6,180\text{ mm}^2 = 1,831,196\text{ N} = \mathbf{1,831.20\text{ kN}}$$

---

## Problem 4: Tower Pad Foundation Bearing Pressure and Overturning Stability

### Problem Statement
A tower pad footing of size $B \times B = 3.2\text{ m} \times 3.2\text{ m}$ and thickness $t_p = 0.65\text{ m}$ is situated at depth $D = 3.50\text{ m}$.
- Chimney size is $0.65\text{ m} \times 0.65\text{ m}$ ($h_c = 2.85\text{ m}$).
- Applied leg reactions under ultimate unbroken wind:
  - Downward thrust: $P_c = 1,100.0\text{ kN}$.
  - Horizontal shear: $H = 90.0\text{ kN}$.
- Soil bulk density: $\gamma = 18.0\text{ kN/m}^3$, concrete density $\gamma_c = 24.0\text{ kN/m}^3$.
- Safe bearing capacity: $\text{SBC} = 250.0\text{ kPa}$.

**Calculate:**
1. Total vertical load at foundation base.
2. Base overturning moment and eccentricity $e$.
3. Maximum and minimum soil bearing pressure.
4. Factor of safety against overturning about the toe ($FS_{\text{OT}}$).

### Detailed Solution:
1. **Total Downward Vertical Force:**
   - Pad concrete weight: $V_p = 3.2^2 \times 0.65 = 6.656\text{ m}^3 \implies W_p = 6.656 \times 24.0 = \mathbf{159.74\text{ kN}}$.
   - Chimney concrete weight: $V_c = 0.65^2 \times 2.85 = 1.204\text{ m}^3 \implies W_c = 1.204 \times 24.0 = \mathbf{28.90\text{ kN}}$.
   - Soil backfill weight:
     $$A_s = 3.2^2 - 0.65^2 = 10.24 - 0.4225 = 9.8175\text{ m}^2$$
     $$W_s = 9.8175 \times 2.85 \times 18.0 = \mathbf{503.64\text{ kN}}$$
   - Total base load:
     $$P_{\text{tot}} = 1,100.0 + 159.74 + 28.90 + 503.64 = \mathbf{1,792.28\text{ kN}}$$

2. **Base Overturning Moment & Eccentricity:**
   $$M_{\text{base}} = H \times D = 90.0\text{ kN} \times 3.50\text{ m} = \mathbf{315.0\text{ kN}\cdot\text{m}}$$
   $$e = \frac{M_{\text{base}}}{P_{\text{tot}}} = \frac{315.0}{1,792.28} = \mathbf{0.1757\text{ m}}$$
   Check middle third: $B/6 = 3.2 / 6 = 0.533\text{ m} > 0.1757\text{ m}$ **[NO TENSION OCCURS]**.

3. **Soil Bearing Pressures:**
   $$A = 3.2 \times 3.2 = 10.24\text{ m}^2$$
   $$q_{\max} = \frac{P_{\text{tot}}}{A} \left(1 + \frac{6e}{B}\right) = \frac{1,792.28}{10.24} \left(1 + \frac{6 \times 0.1757}{3.2}\right) = 175.03 \times (1 + 0.3294) = \mathbf{232.69\text{ kPa}}$$
   $$q_{\min} = 175.03 \times (1 - 0.3294) = \mathbf{117.37\text{ kPa}} > 0$$
   Check: $q_{\max} = 232.69\text{ kPa} < \text{SBC}_{\text{wind}} = 1.25 \times 250 = 312.5\text{ kPa}$ **[SAFE, MARGIN = +25.5%]**.

4. **Factor of Safety Against Overturning:**
   - Overturning moment: $M_{\text{OT}} = 315.0\text{ kN}\cdot\text{m}$.
   - Restoring moment: $M_R = P_{\text{tot}} \times (B/2) = 1,792.28 \times 1.60 = \mathbf{2,867.65\text{ kN}\cdot\text{m}}$.
   - $$FS_{\text{OT}} = \frac{M_R}{M_{\text{OT}}} = \frac{2,867.65}{315.0} = \mathbf{9.10} \gg 1.50 \quad [\mathbf{EXCEPTIONALLY SAFE}]$$

---

## Problem 5: Conductor Blowout & Swung Clearances to Tower Body Steel

### Problem Statement
A $400\text{ kV}$ suspension tower carries twin ACSR Moose conductors:
- Wind span: $L_w = 380\text{ m}$; Weight span: $L_v = 400\text{ m}$.
- Design wind pressure: $P_w = 1,050\text{ N/m}^2$.
- Conductor: $d = 31.77\text{ mm}, w_c = 19.64\text{ N/m}$.
- Insulator string: Length $L_i = 3.65\text{ m}$, weight $W_i = 2,500\text{ N}$, wind area $A_i = 0.50\text{ m}^2$, $C_{d,i} = 1.2$.
- Tower clearance at rest to diagonal bracing: $C_{\text{rest}} = 4.60\text{ m}$.
- Minimum statutory clearance under switching surge (IS 5613): $2.80\text{ m}$.

**Calculate:**
1. Wind load on conductors and insulator string.
2. Insulator string swing angle $\theta_{\text{swing}}$.
3. Swung clearance to tower steel and code compliance check.

### Detailed Solution:
1. **Transverse Wind Force:**
   - On twin conductors:
     $$F_{w,\text{cond}} = 2 \times [P_w \cdot d \cdot L_w \cdot C_d] = 2 \times [1,050 \times 0.03177 \times 380 \times 1.0] = \mathbf{25,352.5\text{ N}}$$
   - On insulator string:
     $$F_{w,\text{ins}} = P_w \cdot A_i \cdot C_{d,i} = 1,050 \times 0.50 \times 1.2 = \mathbf{630.0\text{ N}}$$
   - Total effective transverse force:
     $$F_{\text{trans}} = F_{w,\text{cond}} + 0.5 F_{w,\text{ins}} = 25,352.5 + 315.0 = \mathbf{25,667.5\text{ N}}$$

2. **Total Vertical Force:**
   $$W_{\text{vert}} = 2 \times (w_c \cdot L_v) + W_i = 2 \times (19.64 \times 400) + 2,500 = 15,712.0 + 2,500 = \mathbf{18,212.0\text{ N}}$$

3. **Swing Angle:**
   $$\tan\theta_{\text{swing}} = \frac{25,667.5}{18,212.0} = 1.4094 \implies \mathbf{\theta_{\text{swing}} = 54.64^\circ}$$

4. **Horizontal Deflection of Clamp:**
   $$\Delta x = L_i \sin\theta_{\text{swing}} = 3.65 \times \sin(54.64^\circ) = 3.65 \times 0.8155 = \mathbf{2.977\text{ m}}$$

5. **Remaining Air Clearance:**
   $$C_{\text{actual}} = C_{\text{rest}} - \Delta x = 4.60 - 2.977 = \mathbf{1.623\text{ m}}$$
   Compare with IS 5613 requirement ($2.80\text{ m}$):
   $$\mathbf{1.623\text{ m} < 2.80\text{ m} \implies \text{CRITICAL ELECTRICAL CLEARANCE FAILURE!}}$$
   *Mitigation:* Convert to V-string assembly or add $+1.5\text{ m}$ cross-arm extension.

---

## Problem 6: Broken-Wire Longitudinal Pull & Torsional Moment on Tower Body

### Problem Statement
A $400\text{ kV}$ Double-Circuit tension dead-end tower carries twin ACSR Moose per phase.
- Everyday tension per sub-conductor: $T_{\text{EDS}} = 35.46\text{ kN}$ ($70.92\text{ kN}$ per phase bundle).
- Bottom cross-arm attachment: Elevation $Y = 22.0\text{ m}$, outreach $e_x = 7.5\text{ m}$ from tower centerline.
- Tower waist width at cross-arm level: $b_w = 2.60\text{ m}$.

**Calculate per IS 802:**
1. Design unbalanced longitudinal broken-wire pull ($F_L$).
2. Base overturning moment in the longitudinal direction ($M_L$).
3. Torsional twisting moment on the tower body ($M_z$).
4. Torsional leg shear couple.

### Detailed Solution:
1. **Design Unbalanced Pull:**
   For a tension dead-end tower, IS 802 dictates $\psi = 1.00$:
   $$\mathbf{F_L = 1.00 \times 70.92\text{ kN} = 70.92\text{ kN}}$$

2. **Longitudinal Overturning Moment at Base:**
   $$M_L = F_L \cdot Y = 70.92\text{ kN} \times 22.0\text{ m} = \mathbf{1,560.24\text{ kN}\cdot\text{m}}$$

3. **Torsional Twisting Moment on Tower Body:**
   $$M_z = F_L \cdot e_x = 70.92\text{ kN} \times 7.50\text{ m} = \mathbf{531.90\text{ kN}\cdot\text{m}}$$

4. **Torsional Force Transferred to Corner Legs:**
   The torsional moment is resisted by a horizontal shear couple across the tower waist ($b_w = 2.60\text{ m}$):
   $$V_{\text{torsion, leg}} = \frac{M_z}{2 \cdot b_w} = \frac{531.90}{2 \times 2.60} = \frac{531.90}{5.20} = \mathbf{102.29\text{ kN}}$$

---

## Problem 7: Bored Cast-in-Situ Pile Group Uplift in Marine Clay (IS 2911)

### Problem Statement
A pile group consisting of 3 bored cast-in-situ piles ($\phi 800\text{ mm}$, length $16.0\text{ m}$) arranged in an equilateral triangle ($s = 2.40\text{ m}$) supports a tower corner leg in marine clay.
- Average undrained cohesion: $c_u = 40.0\text{ kPa}$.
- Adhesion factor: $\alpha = 0.55$.
- Submerged pile weight: $W_{\text{pile}}' = 114.1\text{ kN}$ per pile.
- Factored leg uplift demand: $T = 850.0\text{ kN}$.

**Calculate:**
1. Single pile ultimate uplift capacity ($Q_{tu,single}$).
2. Sum of individual piles vs. block pullout capacity.
3. Safe allowable uplift capacity ($\text{FOS} = 2.0$) and reserve margin.

### Detailed Solution:
1. **Single Pile Ultimate Uplift:**
   - Shaft area: $A_s = \pi \cdot d \cdot L = \pi \times 0.80 \times 16.0 = \mathbf{40.21\text{ m}^2}$.
   - Skin friction: $f_s = \alpha \cdot c_u = 0.55 \times 40.0 = \mathbf{22.0\text{ kPa}}$.
   - Shaft friction capacity: $Q_{su} = 22.0 \times 40.21 = \mathbf{884.62\text{ kN}}$.
   - $Q_{tu,single} = Q_{su} + W_{\text{pile}}' = 884.62 + 114.1 = \mathbf{998.72\text{ kN}}$.

2. **Group Capacity:**
   - Sum of 3 individual piles:
     $$\sum Q_{tu} = 3 \times 998.72 = \mathbf{2,996.16\text{ kN}}$$
   - Block perimeter: $P_{\text{block}} = 3 s + \pi d = 3(2.4) + \pi(0.8) = \mathbf{9.713\text{ m}}$.
   - Block shear: $Q_{\text{block}} = P_{\text{block}} \cdot L \cdot c_u = 9.713 \times 16.0 \times 40.0 = \mathbf{6,216.32\text{ kN}} \gg 2,996.16\text{ kN}$.
   - Governing ultimate group uplift: $Q_{tu,\text{gov}} = \mathbf{2,996.16\text{ kN}}$.

3. **Safe Allowable Uplift Capacity:**
   $$Q_{\text{safe}} = \frac{2,996.16}{2.0} = \mathbf{1,498.08\text{ kN}}$$
   $$\text{Demand } T = 850.0\text{ kN} < 1,498.08\text{ kN} \quad [\mathbf{SAFE, MARGIN = +76.2\%}]$$

---

## Problem 8: Bolted Joint Double-Shear, Bearing & Block Shear Tear-Out (IS 800 / IS 802)

### Problem Statement
A transmission tower leg splice carries a factored tensile uplift of $T = 650.0\text{ kN}$.
- Leg section: ISA $150 \times 150 \times 12\text{ mm}$ ($f_y = 350\text{ MPa}, f_u = 490\text{ MPa}$).
- Splice: Double cover plates ($t = 8\text{ mm}$ inner, $t = 8\text{ mm}$ outer).
- Bolts: M20 Grade 5.6 ($f_{ub} = 500\text{ MPa}, f_{yb} = 300\text{ MPa}, d_0 = 22\text{ mm}$).
- Pitch $p = 60\text{ mm}$, edge distance $e = 35\text{ mm}$.

**Calculate:**
1. Bolt double shear capacity ($V_{dsb}$).
2. Bolt bearing capacity on $12\text{ mm}$ angle leg ($V_{dpb}$).
3. Number of bolts required.
4. Block shear tear-out capacity of the angle section.

### Detailed Solution:
1. **Double Shear Capacity of M20 Bolt:**
   $$\tau_{dsb} = \frac{f_{ub}}{\sqrt{3} \cdot \gamma_{mb}} = \frac{500}{\sqrt{3} \times 1.25} = 230.94\text{ N/mm}^2$$
   - In double shear ($1$ thread plane $+ 1$ shank plane):
     $$A_{nb} = 245\text{ mm}^2, \quad A_{sb} = 314\text{ mm}^2$$
     $$V_{dsb} = 230.94 \times (245 + 314) \times 10^{-3} = 230.94 \times 559 \times 10^{-3} = \mathbf{129.10\text{ kN}}$$

2. **Bearing Capacity on $12\text{ mm}$ Angle Leg ($f_u = 490\text{ MPa}$):**
   $$k_b = \min \left[ \frac{35}{3 \times 22}, \frac{60}{3 \times 22} - 0.25, \frac{500}{490}, 1.0 \right] = \min [0.530, 0.659, 1.02, 1.0] = \mathbf{0.530}$$
   $$V_{dpb} = \frac{2.5 \, k_b \cdot d \cdot t \cdot f_u}{\gamma_{mb}} = \frac{2.5 \times 0.530 \times 20 \times 12 \times 490}{1.25} = \frac{155,820}{1.25} = \mathbf{124.66\text{ kN}}$$

3. **Governing Bolt Value & Quantity:**
   $$V_{\text{bolt}} = \min(V_{dsb}, V_{dpb}) = \min(129.10, 124.66) = \mathbf{124.66\text{ kN}}$$
   $$n = \frac{T}{V_{\text{bolt}}} = \frac{650.0}{124.66} = 5.21 \implies \text{Adopt } \mathbf{6 \text{ Bolts M20 (Grade 5.6)}}$$

4. **Block Shear Capacity ($T_{db}$):**
   Arranged in 2 rows of 3 bolts each ($L_v = 2 \times 60 = 120\text{ mm}$, $e_v = 35\text{ mm}$):
   - Shear plane length $L_s = 120 + 35 = 155\text{ mm}$.
   - $A_{vg} = 2 \times (155 \times 12) = 3,720\text{ mm}^2$
   - $A_{vn} = 2 \times [(155 - 2.5 \times 22) \times 12] = 2 \times [100 \times 12] = 2,400\text{ mm}^2$
   - Tension plane width $w_t = 50\text{ mm}$:
     - $A_{tg} = 50 \times 12 = 600\text{ mm}^2$
     - $A_{tn} = (50 - 0.5 \times 22) \times 12 = 39 \times 12 = 468\text{ mm}^2$
   $$T_{db1} = \frac{A_{vg} f_y}{\sqrt{3} \gamma_{m0}} + \frac{0.9 A_{tn} f_u}{\gamma_{m1}} = \frac{3,720 \times 350}{\sqrt{3} \times 1.10} + \frac{0.9 \times 468 \times 490}{1.25} = 683.37 + 165.11 = \mathbf{848.48\text{ kN}}$$
   $$T_{db2} = \frac{0.9 A_{vn} f_u}{\sqrt{3} \gamma_{m1}} + \frac{A_{tg} f_y}{\gamma_{m0}} = \frac{0.9 \times 2,400 \times 490}{\sqrt{3} \times 1.25} + \frac{600 \times 350}{1.10} = 488.91 + 190.91 = \mathbf{679.82\text{ kN}}$$
   $$T_{db} = \min(848.48, 679.82) = \mathbf{679.82\text{ kN}} > 650.0\text{ kN} \quad [\mathbf{SAFE AGAINST TEAR-OUT}]$$
