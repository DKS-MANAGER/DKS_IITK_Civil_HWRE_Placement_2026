# Comprehensive Assessment Numerical Problems

> **Scope:** Advanced multi-step engineering numerical problems covering tower reactions, foundation sizing, steel angle buckling, and catenary clearances `[PRACTICE]`.

---

## Problem 1: Tower Leg Reaction & Uplift Derivation

### Problem Statement
A $400\text{ kV}$ double-circuit tangent tower has the following characteristics:
- Total tower height to top cross-arm: $H = 48\text{ m}$.
- Base footing width: $B = 9.0\text{ m}$ (square base).
- Total vertical dead weight of tower steel + conductors + insulators: $W = 360\text{ kN}$.
- Total transverse horizontal wind force acting on conductors, insulators, and tower body: $V_{transverse} = 220\text{ kN}$, acting at an effective centroid height $z_w = 28.0\text{ m}$ above foundation top.
**Calculate:**
1. Total overturning moment at base ($M_{OT}$).
2. Maximum downward leg compression force ($P_{comp}$).
3. Maximum net upward leg uplift force ($P_{uplift}$).

### Solution Steps
1. **Overturning Moment:**
   $$M_{OT} = V_{transverse} \times z_w = 220\text{ kN} \times 28.0\text{ m} = 6,160\text{ kN}\cdot\text{m}$$
2. **Push-Pull Couple on Corner Legs:**
   Under transverse wind, the two leeward legs resist compression and the two windward legs resist uplift. The lever arm between leg pairs is base width $B = 9.0\text{ m}$.
   $$F_{couple} = \frac{M_{OT}}{2 \cdot B} = \frac{6,160}{2 \times 9.0} = \frac{6,160}{18.0} = 342.22\text{ kN}$$
3. **Dead Weight per Leg:**
   $$W_{leg} = \frac{W}{4} = \frac{360\text{ kN}}{4} = 90.00\text{ kN} \quad (\text{acting downwards})$$
4. **Maximum Leg Compression (Leeward Leg):**
   $$P_{comp} = W_{leg} + F_{couple} = 90.00 + 342.22 = 432.22\text{ kN}$$
5. **Maximum Leg Uplift (Windward Leg):**
   $$P_{uplift} = -W_{leg} + F_{couple} = -90.00 + 342.22 = +252.22\text{ kN} \quad (\text{Net Uplift})$$
- **Engineering Result:** The windward foundation must be designed to anchor an ultimate net vertical pull-out force of **$252.22\text{ kN}$**.

---

## Problem 2: Conductor Catenary vs. Parabolic Sag & River-Crossing Clearance

### Problem Statement
A $400\text{ kV}$ double-circuit river crossing has a long span $L = 900\text{ m}$.
- Conductor: Quad bundle ACSR Moose, resultant weight $w = 20.0\text{ N/m}$ per sub-conductor.
- Horizontal tension $T_0 = 45.0\text{ kN} = 45,000\text{ N}$.
- Conductor attachment elevation on both river banks $= 65.0\text{ m}$ above High Flood Level (HFL).
- Statutory minimum clearance above river navigation HFL per CEA Regulation 61 is $18.0\text{ m}$.
**Calculate:**
1. Conductor sag using the exact catenary formulation ($S_{cat}$).
2. Conductor sag using the parabolic approximation ($S_{par}$).
3. The percentage discrepancy between catenary and parabolic formulas.
4. River navigation clearance and compliance verification.

### Solution Steps
1. **Catenary Parameter:**
   $$c = \frac{T_0}{w} = \frac{45,000\text{ N}}{20.0\text{ N/m}} = 2,250\text{ m}$$
2. **Exact Catenary Sag:**
   $$S_{cat} = c \left[\cosh\left(\frac{L}{2c}\right) - 1\right] = 2,250 \left[\cosh\left(\frac{900}{2 \times 2,250}\right) - 1\right] = 2,250 [\cosh(0.20) - 1]$$
   $$\cosh(0.20) = 1.020067$$
   $$S_{cat} = 2,250 \times (1.020067 - 1) = 2,250 \times 0.020067 = 45.15\text{ m}$$
3. **Parabolic Approximation:**
   $$S_{par} = \frac{w L^2}{8 T_0} = \frac{20.0 \times (900)^2}{8 \times 45,000} = \frac{16,200,000}{360,000} = 45.00\text{ m}$$
4. **Discrepancy Evaluation:**
   $$\Delta S = 45.15 - 45.00 = 0.15\text{ m} \implies \% \text{ Error} = \frac{0.15}{45.15} \times 100 = 0.33\%$$
   - While parabolic sag is accurate for standard $400\text{ m}$ spans, for long river crossings ($900\text{ m}$), the catenary formula captures an extra $15\text{ cm}$ of sag that is vital for navigation safety.
5. **Clearance Verification above HFL:**
   $$h_{clear} = 65.00\text{ m} - S_{cat} = 65.00 - 45.15 = 19.85\text{ m}$$
   - Compare with CEA Regulation 61 ($18.00\text{ m}$):
   $$h_{clear} = 19.85\text{ m} > 18.00\text{ m} \quad \text{[COMPLIANT with 1.85 m margin]}$$

---

## Problem 3: Equal Angle Strut Compressive Capacity per IS 802

### Problem Statement
A corner leg member of a $765\text{ kV}$ tower is composed of ISA $200 \times 200 \times 16$ ($A = 61.8\text{ cm}^2 = 6,180\text{ mm}^2$, $r_x = r_y = 6.12\text{ cm} = 61.2\text{ mm}$, $r_v = 3.91\text{ cm} = 39.1\text{ mm}$) of Grade E350 steel ($f_y = 350\text{ MPa}$, $E = 200,000\text{ MPa}$).
- Unsupported length between panel joints: $L = 3.60\text{ m} = 3,600\text{ mm}$.
- Member is connected on both legs at panel points (concentric leg behavior, buckling about $r_x$).
**Determine:**
1. Slenderness ratio $\lambda$ and verify IS 802 leg limit ($\lambda \le 120$).
2. Transition slenderness $C_c$.
3. Allowable compressive stress $F_{cd}$ and compressive capacity $P_{cap}$.

### Solution Steps
1. **Slenderness Ratio:**
   $$\lambda = \frac{L}{r_x} = \frac{3,600\text{ mm}}{61.2\text{ mm}} = 58.82$$
   - Check against IS 802 limit for leg members: $\lambda = 58.82 \le 120$ **[PASSED]**.
2. **Transition Slenderness ($C_c$):**
   $$C_c = \pi \sqrt{\frac{2 E}{f_y}} = \pi \sqrt{\frac{2 \times 200,000}{350}} = \pi \sqrt{1142.86} = \pi \times 33.806 = 106.21$$
3. **Allowable Compressive Stress ($F_{cd}$):**
   Because $\lambda = 58.82 < C_c = 106.21$, inelastic buckling governs:
   $$F_{cd} = \left[1 - 0.5 \left(\frac{\lambda}{C_c}\right)^2\right] \cdot f_y = \left[1 - 0.5 \left(\frac{58.82}{106.21}\right)^2\right] \times 350$$
   $$\frac{58.82}{106.21} = 0.5538 \implies (0.5538)^2 = 0.3067$$
   $$F_{cd} = [1 - 0.5(0.3067)] \times 350 = [1 - 0.1534] \times 350 = 0.8466 \times 350 = 296.31\text{ MPa}$$
4. **Compressive Load Capacity:**
   $$P_{cap} = F_{cd} \cdot A = 296.31\text{ N/mm}^2 \times 6,180\text{ mm}^2 = 1,831,196\text{ N} = 1,831.20\text{ kN}$$

---

## Problem 4: Tower Pad Foundation Bearing Pressure and Overturning Stability

### Problem Statement
A tower pad footing of size $B \times B = 3.2\text{ m} \times 3.2\text{ m}$ and thickness $t_p = 0.65\text{ m}$ is situated at depth $D = 3.5\text{ m}$.
Chimney size is $0.65\text{ m} \times 0.65\text{ m}$ ($h_c = 2.85\text{ m}$).
- Applied leg reactions under ultimate unbroken wind:
  - Downward thrust: $P_c = 1,100.0\text{ kN}$.
  - Horizontal shear: $H = 90.0\text{ kN}$.
- Soil bulk density: $\gamma = 18.0\text{ kN/m}^3$, concrete density $\gamma_c = 24.0\text{ kN/m}^3$.
- Safe bearing capacity: $SBC = 250\text{ kPa}$.
**Calculate:**
1. Total vertical load at foundation base.
2. Base overturning moment and eccentricity.
3. Maximum and minimum soil bearing pressure.
4. Factor of safety against overturning about the toe ($FS_{OT}$).

### Solution Steps
1. **Total Downward Vertical Force:**
   - Pad concrete weight: $V_p = 3.2^2 \times 0.65 = 6.656\text{ m}^3 \implies W_p = 6.656 \times 24.0 = 159.74\text{ kN}$.
   - Chimney concrete weight: $V_c = 0.65^2 \times 2.85 = 1.204\text{ m}^3 \implies W_c = 1.204 \times 24.0 = 28.90\text{ kN}$.
   - Soil backfill weight:
     $$A_s = 3.2^2 - 0.65^2 = 10.24 - 0.4225 = 9.8175\text{ m}^2$$
     $$W_s = 9.8175 \times 2.85 \times 18.0 = 503.64\text{ kN}$$
   - Total base load:
     $$P_{tot} = 1,100.0 + 159.74 + 28.90 + 503.64 = 1,792.28\text{ kN}$$
2. **Base Overturning Moment & Eccentricity:**
   $$M_{base} = H \times D = 90.0\text{ kN} \times 3.5\text{ m} = 315.0\text{ kN}\cdot\text{m}$$
   $$e = \frac{M_{base}}{P_{tot}} = \frac{315.0}{1,792.28} = 0.1757\text{ m}$$
   - Check middle third: $B/6 = 3.2 / 6 = 0.533\text{ m} > 0.1757\text{ m}$ **[NO TENSION]**.
3. **Soil Bearing Pressures:**
   $$A = 3.2 \times 3.2 = 10.24\text{ m}^2$$
   $$q_{max} = \frac{P_{tot}}{A} \left(1 + \frac{6e}{B}\right) = \frac{1,792.28}{10.24} \left(1 + \frac{6 \times 0.1757}{3.2}\right) = 175.03 \times (1 + 0.3294) = 232.69\text{ kPa}$$
   $$q_{min} = 175.03 \times (1 - 0.3294) = 117.37\text{ kPa} > 0$$
   - Verification: $q_{max} = 232.69\text{ kPa} < SBC_{wind} = 1.25 \times 250 = 312.5\text{ kPa}$ **[SAFE WITH 25.5% MARGIN]**.
4. **Factor of Safety Against Overturning:**
   - Overturning moment: $M_{OT} = 315.0\text{ kN}\cdot\text{m}$.
   - Restoring moment: $M_R = P_{tot} \times (B/2) = 1,792.28 \times 1.60 = 2,867.65\text{ kN}\cdot\text{m}$.
   - $$FS_{OT} = \frac{M_R}{M_{OT}} = \frac{2,867.65}{315.0} = 9.10 \gg 1.50 \quad \text{[EXCEPTIONALLY SAFE]}$$
