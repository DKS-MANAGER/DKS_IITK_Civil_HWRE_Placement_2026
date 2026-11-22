# Worked Numerical Problems: Foundation Uplift, Bearing, Sizing & Piles

> **Scope:** Complete step-by-step engineering calculations covering all 7 mandatory foundation design scenarios per IS 4091, IS 1904, IS 2911, and IS 456 `[PRACTICE]` `[STANDARD]`.

---

## Problem 1: Pad & Chimney Foundation Uplift Stability Check

### Problem Statement
A $400\text{ kV}$ double-circuit tension tower produces the following design leg reactions at foundation top under ultimate broken-wire loading:
- Ultimate Leg Uplift Force: $P_{uplift} = 450.0\text{ kN}$.
- Ultimate Horizontal Base Shear: $H = 65.0\text{ kN}$.
- Foundation Depth: $D = 3.0\text{ m}$.
- Pad Footing Dimensions: $B \times B = 2.4\text{ m} \times 2.4\text{ m}$; Pad thickness $t_p = 0.5\text{ m}$.
- Concrete Chimney: Square $b_c \times b_c = 0.5\text{ m} \times 0.5\text{ m}$; Height $h_c = 2.5\text{ m}$.
- Geotechnical Profile:
  - Soil: Medium dense silty sand, bulk density $\gamma_{moist} = 18.0\text{ kN/m}^3$.
  - Groundwater table: Situated at $1.0\text{ m}$ below ground level.
  - Saturated soil unit weight $\gamma_{sat} = 19.5\text{ kN/m}^3$; Submerged unit weight $\gamma' = 19.5 - 9.81 = 9.69\text{ kN/m}^3$.
  - Unit weight of reinforced concrete $\gamma_c = 24.0\text{ kN/m}^3$.
  - Uplift frustum angle: $\theta = 20^\circ$ in dry zone (top $1\text{ m}$), $\theta = 10^\circ$ in submerged zone (bottom $2\text{ m}$).
**Perform the uplift stability check** and calculate the Factor of Safety ($FS_{uplift}$).

### Step-by-Step Solution

#### Step 1: Weight of Foundation Concrete ($W_c$)
- Volume of Base Pad: $V_{pad} = 2.4\text{ m} \times 2.4\text{ m} \times 0.5\text{ m} = 2.880\text{ m}^3$.
- Volume of Chimney: $V_{chimney} = 0.5\text{ m} \times 0.5\text{ m} \times 2.5\text{ m} = 0.625\text{ m}^3$.
- Total Concrete Volume: $V_c = 2.880 + 0.625 = 3.505\text{ m}^3$.
- Because GWT is at $1.0\text{ m}$ depth:
  - Dry concrete (top $1.0\text{ m}$ chimney): $V_{c,dry} = 0.5 \times 0.5 \times 1.0 = 0.250\text{ m}^3$.
  - Submerged concrete (bottom $2.0\text{ m}$): $V_{c,sub} = 3.505 - 0.250 = 3.255\text{ m}^3$.
- Effective Concrete Weight:
  $$W_c = V_{c,dry} \cdot \gamma_c + V_{c,sub} \cdot (\gamma_c - \gamma_w) = (0.250 \times 24.0) + (3.255 \times [24.0 - 9.81]) = 6.00 + (3.255 \times 14.19) = 52.188\text{ kN}$$

#### Step 2: Weight of Resisting Soil Frustum ($W_s$)
Calculate soil volume in two horizontal slices:
- **Slice 1 (Submerged Zone: Depth 1.0 m to 3.0 m, Thickness $D_1 = 2.0\text{ m}$, $\theta = 10^\circ$):**
  - Bottom width: $B_0 = 2.4\text{ m}$.
  - Top width at GWT ($1.0\text{ m}$ depth): $B_1 = B_0 + 2 D_1 \tan(10^\circ) = 2.4 + 2(2.0)(0.1763) = 3.105\text{ m}$.
  - Frustum Volume:
    $$V_{frust,1} = \frac{2.0}{3} [(2.4)^2 + (3.105)^2 + (2.4 \times 3.105)] = \frac{2.0}{3} [5.760 + 9.641 + 7.452] = 15.235\text{ m}^3$$
  - Deduct submerged concrete: $V_{s,sub} = 15.235 - 3.255 = 11.980\text{ m}^3$.
  - Submerged Soil Weight: $W_{s,sub} = 11.980\text{ m}^3 \times 9.69\text{ kN/m}^3 = 116.086\text{ kN}$.

- **Slice 2 (Dry Zone: Depth 0.0 m to 1.0 m, Thickness $D_2 = 1.0\text{ m}$, $\theta = 20^\circ$):**
  - Bottom width: $B_1 = 3.105\text{ m}$.
  - Top width at Ground Level: $B_2 = B_1 + 2 D_2 \tan(20^\circ) = 3.105 + 2(1.0)(0.3640) = 3.833\text{ m}$.
  - Frustum Volume:
    $$V_{frust,2} = \frac{1.0}{3} [(3.105)^2 + (3.833)^2 + (3.105 \times 3.833)] = \frac{1.0}{3} [9.641 + 14.692 + 11.901] = 12.078\text{ m}^3$$
  - Deduct dry chimney: $V_{s,dry} = 12.078 - 0.250 = 11.828\text{ m}^3$.
  - Dry Soil Weight: $W_{s,dry} = 11.828\text{ m}^3 \times 18.0\text{ kN/m}^3 = 212.904\text{ kN}$.

#### Step 3: Total Resisting Uplift Capacity & Factor of Safety
$$U_{total} = W_c + W_{s,sub} + W_{s,dry} = 52.188 + 116.086 + 212.904 = 381.178\text{ kN}$$
$$FS = \frac{381.18\text{ kN}}{450.00\text{ kN}} = 0.847 < 1.00 \quad \text{[UNSAFE: Remediate by enlarging pad or deepening]}$$

---

## Problem 2: Pad Foundation Bearing Pressure Check

### Problem Statement
A transmission tower leg transmits the following ultimate compression forces under maximum intact wind:
- Axial downward thrust: $P_{comp} = 850.0\text{ kN}$.
- Transverse shear at chimney top: $V_x = 75.0\text{ kN}$.
- Longitudinal shear at chimney top: $V_y = 35.0\text{ kN}$.
- Pad dimensions: $B \times B = 3.0\text{ m} \times 3.0\text{ m}$, thickness $t_p = 0.6\text{ m}$, foundation depth $D = 3.2\text{ m}$.
- Chimney size: $0.6\text{ m} \times 0.6\text{ m}$, height above pad $= 2.6\text{ m}$.
- Safe Bearing Capacity of soil: $SBC = 220.0\text{ kPa}$.
- Allowable increase for wind loading per IS 1904: $25\% \implies SBC_{wind} = 1.25 \times 220 = 275.0\text{ kPa}$.
**Calculate the maximum and minimum soil bearing pressures and check eccentricity.**

### Step-by-Step Solution
1. **Total Downward Vertical Force ($P_{total}$):**
   - Base pad concrete weight: $V_p = 3.0 \times 3.0 \times 0.6 = 5.40\text{ m}^3 \implies W_p = 5.40 \times 24.0 = 129.6\text{ kN}$.
   - Chimney concrete weight: $V_c = 0.6 \times 0.6 \times 2.6 = 0.936\text{ m}^3 \implies W_c = 0.936 \times 24.0 = 22.46\text{ kN}$.
   - Soil overburden weight on footing lips (assuming $\gamma = 18\text{ kN/m}^3$):
     $$A_{soil} = (3.0 \times 3.0) - (0.6 \times 0.6) = 9.0 - 0.36 = 8.64\text{ m}^2$$
     $$W_{soil} = 8.64 \times 2.6 \times 18.0 = 404.35\text{ kN}$$
   - Total vertical load at foundation base:
     $$P_{total} = P_{comp} + W_p + W_c + W_{soil} = 850.0 + 129.6 + 22.46 + 404.35 = 1,406.41\text{ kN}$$

2. **Base Overturning Moments at Base Level:**
   - Total height from chimney top to base $= 2.6 + 0.6 = 3.2\text{ m}$.
   - Moment about Y-axis: $M_y = V_x \times 3.2\text{ m} = 75.0 \times 3.2 = 240.0\text{ kN}\cdot\text{m}$.
   - Moment about X-axis: $M_x = V_y \times 3.2\text{ m} = 35.0 \times 3.2 = 112.0\text{ kN}\cdot\text{m}$.

3. **Eccentricity Verification:**
   $$e_x = \frac{M_y}{P_{total}} = \frac{240.0}{1406.41} = 0.1706\text{ m}$$
   $$e_y = \frac{M_x}{P_{total}} = \frac{112.0}{1406.41} = 0.0796\text{ m}$$
   - Kern limit for no tension: $B/6 = 3.0 / 6 = 0.50\text{ m}$.
   - Check: $e_x + e_y = 0.1706 + 0.0796 = 0.2502\text{ m} \le 0.50\text{ m}$ **[NO SEPARATION/TENSION]**.

4. **Maximum and Minimum Bearing Pressures:**
   $$q = \frac{P_{total}}{B^2} \left[1 \pm \frac{6 e_x}{B} \pm \frac{6 e_y}{B}\right]$$
   $$\frac{P_{total}}{B^2} = \frac{1406.41}{9.0} = 156.27\text{ kPa}$$
   $$q_{max} = 156.27 \left[1 + \frac{6(0.1706)}{3.0} + \frac{6(0.0796)}{3.0}\right] = 156.27 [1 + 0.3412 + 0.1592] = 156.27 \times 1.5004 = 234.47\text{ kPa}$$
   $$q_{min} = 156.27 [1 - 0.3412 - 0.1592] = 156.27 \times 0.4996 = 78.07\text{ kPa} > 0 \quad \text{[FULL BASE BEARING]}$$
   - Verify against allowable: $q_{max} = 234.47\text{ kPa} < SBC_{wind} = 275.0\text{ kPa}$ **[PASSED with 14.7% margin]**.

---

## Problem 3: Foundation Overturning Stability Check

### Problem Statement
Using the same foundation from Problem 2 ($P_{comp} = 850\text{ kN}$, $V_{resultant} = \sqrt{75^2 + 35^2} = 82.76\text{ kN}$, $D = 3.2\text{ m}$, $B = 3.0\text{ m}$), evaluate the Factor of Safety against overturning about the toe ($FS_{OT}$) under:
1. Normal intact condition (mandated $FS_{OT} \ge 1.50$).
2. Broken wire condition (mandated $FS_{OT} \ge 1.20$).

### Step-by-Step Solution
1. **Overturning Moment about Base Toe:**
   $$M_{OT} = V_{resultant} \times D = 82.76\text{ kN} \times 3.2\text{ m} = 264.83\text{ kN}\cdot\text{m}$$
2. **Restoring Moment ($M_R$):**
   The restoring moment is provided by the downward vertical loads acting at the footing center ($B/2 = 1.5\text{ m}$):
   $$M_R = P_{total} \times \frac{B}{2} = 1,406.41\text{ kN} \times 1.5\text{ m} = 2,109.62\text{ kN}\cdot\text{m}$$
3. **Factor of Safety ($FS_{OT}$):**
   $$FS_{OT} = \frac{M_R}{M_{OT}} = \frac{2,109.62}{264.83} = 7.97$$
   - Since $FS_{OT} = 7.97 \gg 1.50$, overturning stability is exceptionally robust.

---

## Problem 4: Foundation Sliding Stability Check

### Problem Statement
For the foundation in Problem 2, evaluate the Factor of Safety against base sliding ($FS_{sliding}$) assuming:
- Interface friction coefficient between PCC mud mat and hard silty sand $\mu = \tan(0.67 \phi) = \tan(20^\circ) = 0.364$.
- Base shear force $H = 82.76\text{ kN}$.
- Passive earth resistance against the pad face is neglected for conservative design.

### Step-by-Step Solution
1. **Total Downward Vertical Normal Force:**
   $$N = P_{total} = 1,406.41\text{ kN}$$
2. **Available Frictional Resistance:**
   $$F_{friction} = \mu \cdot N = 0.364 \times 1,406.41\text{ kN} = 511.93\text{ kN}$$
3. **Factor of Safety Against Sliding:**
   $$FS_{sliding} = \frac{F_{friction}}{H} = \frac{511.93\text{ kN}}{82.76\text{ kN}} = 6.19$$
   - Mandatory IS 4091 requirement: $FS_{sliding} \ge 1.50$ (Intact) and $\ge 1.20$ (Broken Wire).
   - $FS_{sliding} = 6.19 \ge 1.50$ **[PASSED]**.

---

## Problem 5: Foundation Sizing Formulation for Uplift & Bearing

### Problem Statement
A $765\text{ kV}$ suspension tower corner leg is subjected to:
- Ultimate downward compression: $P_c = 1,200.0\text{ kN}$.
- Ultimate uplift tension: $P_u = 680.0\text{ kN}$.
- Soil parameters: $\gamma = 18.5\text{ kN/m}^3$, $\phi = 30^\circ$, frustum angle $\theta = 20^\circ$, dry conditions (GWT deep).
- Allowable bearing capacity: $q_a = 250\text{ kPa}$.
- Chimney size is fixed at $0.65\text{ m} \times 0.65\text{ m}$. Foundation depth $D = 3.5\text{ m}$.
**Determine the required base pad width $B$ to satisfy both bearing capacity and uplift ($FS_{uplift} \ge 1.50$).**

### Step-by-Step Solution
1. **Initial Sizing for Bearing Capacity:**
   $$A_{req} \approx \frac{P_c \times 1.15}{q_a} = \frac{1200 \times 1.15}{250} = 5.52\text{ m}^2 \implies B \ge \sqrt{5.52} = 2.35\text{ m}$$
2. **Sizing for Uplift Capacity ($FS_{uplift} \ge 1.50$):**
   - Required resisting capacity: $U_{req} = 1.50 \times P_u = 1.50 \times 680 = 1,020\text{ kN}$.
   - Let us test pad width $B = 3.2\text{ m}$ with pad thickness $t_p = 0.65\text{ m}$ ($h_c = 2.85\text{ m}$):
     - $V_p = 3.2^2 \times 0.65 = 6.656\text{ m}^3 \implies W_p = 159.74\text{ kN}$.
     - $V_c = 0.65^2 \times 2.85 = 1.204\text{ m}^3 \implies W_c = 28.90\text{ kN}$.
     - Total Concrete Weight $W_{conc} = 188.64\text{ kN}$.
     - Frustum top width at ground: $B_{top} = 3.2 + 2(3.5)\tan(20^\circ) = 3.2 + 2.548 = 5.748\text{ m}$.
     - Total Frustum Volume:
       $$V_{tot} = \frac{3.5}{3} [3.2^2 + 5.748^2 + (3.2 \times 5.748)] = 1.1667 [10.24 + 33.04 + 18.39] = 1.1667 \times 61.67 = 71.95\text{ m}^3$$
     - Soil Volume: $V_s = 71.95 - (6.656 + 1.204) = 64.09\text{ m}^3$.
     - Soil Weight: $W_s = 64.09 \times 18.5\text{ kN/m}^3 = 1,185.67\text{ kN}$.
     - Total Resisting Uplift: $U_{total} = 188.64 + 1,185.67 = 1,374.31\text{ kN}$.
     - Factor of Safety: $FS = 1,374.31 / 680 = 2.02 \ge 1.50$ **[PASSED]**.
- **Final Selected Sizing:** $B = 3.20\text{ m} \times 3.20\text{ m}$, depth $D = 3.50\text{ m}$, pad thickness $t_p = 0.65\text{ m}$.

---

## Problem 6: RCC Footing Structural Reinforcement Design (IS 456)

### Problem Statement
For the pad footing designed in Problem 5 ($B = 3.2\text{ m}$, $t_p = 650\text{ mm}$, chimney $b_c = 650\text{ mm}$), design the flexural reinforcement under maximum upward net soil pressure:
- Factored net upward soil pressure: $q_{nu} = 1.5 \times 165\text{ kPa} = 247.5\text{ kN/m}^2$.
- Concrete Grade: M30 ($f_{ck} = 30\text{ MPa}$), Steel: Fe 500D ($f_y = 500\text{ MPa}$).
- Clear cover $= 50\text{ mm}$, effective depth $d = 650 - 50 - 10 = 590\text{ mm}$.
**Calculate required flexural reinforcement ($A_{st}$) and check one-way shear.**

### Step-by-Step Solution
1. **Critical Section for Bending Moment:**
   The critical section is at the face of the chimney.
   - Cantilever projection: $L_{cant} = \frac{B - b_c}{2} = \frac{3.20 - 0.65}{2} = 1.275\text{ m}$.
   - Factored moment at chimney face for full $3.2\text{ m}$ width:
     $$M_u = q_{nu} \cdot B \cdot \frac{L_{cant}^2}{2} = 247.5 \times 3.20 \times \frac{(1.275)^2}{2} = 792.0 \times 0.8128 = 643.74\text{ kN}\cdot\text{m}$$
2. **Flexural Reinforcement Calculation ($A_{st}$):**
   $$M_u = 0.87 f_y A_{st} d \left(1 - \frac{A_{st} f_y}{B d f_{ck}}\right)$$
   $$R = \frac{M_u}{B d^2} = \frac{643.74 \times 10^6}{3,200 \times (590)^2} = \frac{643,740,000}{1.1139 \times 10^9} = 0.578\text{ N/mm}^2$$
   $$A_{st} = \frac{0.5 f_{ck}}{f_y} \left[1 - \sqrt{1 - \frac{4.59 R}{f_{ck}}}\right] B d$$
   $$A_{st} = \frac{15}{500} \left[1 - \sqrt{1 - \frac{4.59 \times 0.578}{30}}\right] (3,200)(590) = 0.03 [1 - \sqrt{1 - 0.0884}] (1,888,000) = 0.03 [0.0452] (1,888,000) = 2,560\text{ mm}^2$$
   - Minimum reinforcement ($0.12\%$ of gross area):
     $$A_{st,min} = 0.0012 \times 3,200 \times 650 = 2,496\text{ mm}^2 < 2,560\text{ mm}^2$$
   - Provide **16 mm dia bars @ 150 mm c/c** ($A_{st,prov} = 22 \times 201 = 4,422\text{ mm}^2$) in both directions.
3. **One-Way Shear Check at Distance $d$ from Chimney Face:**
   - Shear plane distance from pad outer edge: $x = L_{cant} - d = 1.275 - 0.590 = 0.685\text{ m}$.
   - Factored shear force: $V_u = q_{nu} \times B \times x = 247.5 \times 3.20 \times 0.685 = 542.52\text{ kN}$.
   - Nominal shear stress: $\tau_v = \frac{V_u}{B d} = \frac{542,520}{3,200 \times 590} = 0.287\text{ N/mm}^2$.
   - Percentage steel: $p_t = \frac{4,422 \times 100}{3,200 \times 590} = 0.234\%$.
   - Design shear strength of M30 concrete for $p_t = 0.234\%$ per IS 456 Table 19: $\tau_c \approx 0.36\text{ N/mm}^2$.
   - Check: $\tau_v = 0.287\text{ N/mm}^2 < \tau_c = 0.360\text{ N/mm}^2$ **[SAFE IN SHEAR WITHOUT SHEAR STIRRUPS]**.

---

## Problem 7: Bored Cast-in-Situ Pile Group Capacity in Coastal Clay

### Problem Statement
A $765\text{ kV}$ terminal tower in Jamnagar mudflats transmits an ultimate leg uplift of $P_{u} = 900.0\text{ kN}$ and downward compression of $P_{c} = 1,600.0\text{ kN}$.
Subsurface consists of soft to medium marine clay with undrained cohesion $c_u = 35\text{ kPa}$, adhesion factor $\alpha = 0.60$, effective overburden density $\gamma' = 8.5\text{ kN/m}^3$.
A group of **3 bored cast-in-situ piles** of diameter $d = 800\text{ mm}$ and length $L = 16\text{ m}$ arranged in an equilateral triangle at spacing $s = 2.4\text{ m}$ ($3d$) is proposed. Concrete density $\gamma_c = 24\text{ kN/m}^3$.
**Verify the ultimate and safe uplift capacity of the pile group per IS 2911 (Part 1/Sec 2).**

### Step-by-Step Solution
1. **Single Pile Shaft Uplift Capacity ($Q_{ts}$):**
   - Shaft surface area: $A_s = \pi \cdot d \cdot L = \pi \times 0.80 \times 16.0 = 40.21\text{ m}^2$.
   - Shaft skin friction: $f_s = \alpha \cdot c_u = 0.60 \times 35.0\text{ kPa} = 21.0\text{ kN/m}^2$.
   - Ultimate shaft frictional pullout:
     $$Q_{su} = f_s \cdot A_s = 21.0 \times 40.21 = 844.41\text{ kN}$$
   - Pile self-weight (submerged):
     $$W_{pile}' = \frac{\pi}{4} (0.80)^2 \times 16.0 \times (24.0 - 9.81) = 8.042 \times 14.19 = 114.12\text{ kN}$$
   - Single pile ultimate uplift capacity:
     $$Q_{tu,single} = Q_{su} + W_{pile}' = 844.41 + 114.12 = 958.53\text{ kN}$$

2. **Pile Group Capacity (Block Failure Check):**
   - Perimeter of equilateral triangle enclosing 3 piles at $s = 2.4\text{ m}$:
     $$P_{group} = 3 s + \pi d = 3(2.4) + \pi(0.8) = 7.20 + 2.51 = 9.71\text{ m}$$
   - Enclosed cross-sectional area:
     $$A_{group} = \frac{\sqrt{3}}{4} s^2 + 3 s d + \frac{\pi}{4} d^2 = \frac{1.732}{4}(2.4)^2 + 3(2.4)(0.8) + 0.503 = 2.494 + 5.760 + 0.503 = 8.757\text{ m}^2$$
   - Block shear resistance:
     $$Q_{block,skin} = c_u \cdot P_{group} \cdot L = 35.0 \times 9.71 \times 16.0 = 5,437.60\text{ kN}$$
   - Submerged weight of soil + pile block:
     $$W_{block}' = 8.757 \times 16.0 \times 9.0\text{ kN/m}^3 = 1,261.0\text{ kN}$$
   - Group Block Ultimate Uplift:
     $$Q_{tu,group} = 5,437.60 + 1,261.0 = 6,698.60\text{ kN}$$

3. **Group Efficiency vs. Individual Sum:**
   - Sum of 3 individual piles: $\sum Q_{tu} = 3 \times 958.53 = 2,875.59\text{ kN}$.
   - The governing ultimate uplift capacity is the lower value: $Q_{tu,gov} = 2,875.59\text{ kN}$.

4. **Factor of Safety and Safe Uplift Capacity:**
   - Factor of safety for broken-wire ultimate load per IS 2911: $FS = 2.0$.
   - Safe allowable uplift pullout:
     $$Q_{safe,uplift} = \frac{2,875.59}{2.0} = 1,437.80\text{ kN}$$
   - Applied Ultimate Leg Uplift: $P_u = 900.0\text{ kN}$.
   - Check: $Q_{safe,uplift} = 1,437.80\text{ kN} > 900.00\text{ kN}$ **[PASSED with 59.7% reserve margin]**.
