# Pad and Chimney Foundation Structural & Geotechnical Design (IS 4091 / IS 456)

> **Scope:** Complete design methodology for transmission tower Pad & Chimney footings: truncated pyramid soil uplift capacity, net downward bearing pressure, chimney combined flexure-shear structural design, two-way punching shear, and anchor stub cleat detailing per IS 4091:1979 and IS 456:2000 `[STANDARD]` `[OFFICIAL]`.

---

## 1. Learning Objectives
- Formulate the mathematical expressions for soil uplift pullout capacity under dry and submerged regimes per IS 4091.
- Calculate net foundation soil bearing pressures under combined leg compression ($C_{max}$) and horizontal base shears ($V_T, V_L$).
- Execute the structural concrete design of the chimney as a short column subjected to combined axial tension and biaxial bending.
- Verify two-way punching shear and one-way flexural shear at the chimney-pad interface per IS 456:2000.
- Design the structural steel anchor stub and shear cleats embedded within the foundation.

---

## 2. Engineering Fundamentals
The Pad and Chimney foundation is the standard, most economical foundation for lattice transmission towers in firm terrain:
1. **Chimney (Stem):** A square reinforced concrete pier extending from the top of the pad footing up to $300-500\text{ mm}$ above natural ground level (protecting steel stubs from surface runoff). It encloses the angled structural steel tower leg stub.
2. **Pad (Base Slab):** A wide, reinforced concrete spread slab (typically square or stepped/sloped) that distributes compressive loads over the soil subgrade and anchors the overlying soil prism during uplift.
3. **Anchor Stub & Cleats:** A hot-rolled steel angle matching the tower leg profile embedded deep into the concrete. Steel angle cleats bolted to the stub transfer leg tension and compression into the concrete via direct bearing.

```
PAD AND CHIMNEY STRUCTURAL ELEVATION:
               [Tower Leg Angle]
                      │
               ╔══════╧══════╗  Chimney Top (+300mm above GL)
               ║  ┌───────┐  ║
  ─────────────╫──│ Stub  │──╫───────────── Ground Level
               ║  │ Angle │  ║
               ║  │       │  ║  Chimney Stem (h_c)
               ║  │Cleats ┼──╫──► Concrete Encasement
               ║  │  ===  │  ║
      ┌────────╨──┴───────┴──╨────────┐
      │     Pad Mat Reinforcement     │ Base Pad (Thickness t_p)
      └───────────────────────────────┘
      ◄──────── Base Width B ────────►
```

---

## 3. Physical Interpretation
Load transfer inside a Pad and Chimney foundation involves complex multi-phase structural mechanics:
- **Under Leg Uplift ($T_{max}$):** The tower leg pulls upward on the embedded stub. The stub cleats bear upward against the chimney concrete. The chimney acts as a vertical tension tie, pulling upward on the base pad. The base pad bends upward in double cantilever action, resisted by the gravitational weight of the overlying soil frustum.
- **Under Leg Compression ($C_{max}$):** The stub cleats bear downward into the concrete. The base pad deflects downward, distributing compressive contact pressure into the subgrade. If eccentric lateral shear ($V_T$) acts at the chimney top, trapezoidal or triangular contact pressure develops beneath the pad base.

---

## 4. Governing Equations

### A. Geotechnical Uplift Capacity per IS 4091:1979
$$U_{allow} = \frac{W_{concrete} + W_{soil\\_frustum}}{FoS_{uplift}}$$
where:
- $FoS_{uplift} \ge 1.20$ to $1.25$ for extreme reliability/security load combinations.
- Frustum volume for square pad of width $B$, depth $D_s$, angle of uplift $\theta$:
  $$V_{frustum} = D_s \cdot B^2 + 2 B D_s^2 \tan\theta + \frac{4}{3} D_s^3 \tan^2\theta - V_{chimney\\_embedded}$$

### B. Soil Bearing Pressure Check (Leg Compression $C_{max}$)
Under downward factored load $P = C_{max} + W_{concrete} + W_{soil\\_pad}$ and horizontal base shear $V_{base}$ acting at height $h_{eff}$:
Base Overturning Moment:
$$M_{base} = V_{base} \cdot D_{found}$$
Base Eccentricity:
$$e = \frac{M_{base}}{P}$$
1. If $e \le B/6$ (no tension beneath pad):
   $$q_{max,min} = \frac{P}{B^2} \left(1 \pm \frac{6 e}{B}\right) \le q_{allowable}$$
2. If $e > B/6$ (partial separation):
   $$q_{max} = \frac{2 P}{3 B (B/2 - e)} \le 1.25 \cdot q_{allowable}$$

### C. Structural Chimney Design (Combined Tension & Flexure)
Under uplift $T_{max}$ and transverse shear $V_T$:
- Direct Axial Tensile Force: $P_u = T_{max}$
- Bending Moment at Chimney Base:
  $$M_u = V_T \cdot h_c$$
Required total vertical tension reinforcement area ($A_{st}$):
$$A_{st} = \frac{P_u}{0.87 f_y} + \frac{M_u}{0.87 f_y \cdot d_{eff}}$$
Minimum vertical reinforcement in chimney: $A_{st,min} \ge 0.8\%$ of gross chimney cross-sectional area per IS 456.

### D. Two-Way (Punching) Shear at Chimney-Pad Interface (IS 456 Cl. 31.6)
Critical shear perimeter $b_0$ at distance $d/2$ from the chimney face (chimney width $c_w$, effective pad depth $d$):
$$b_0 = 4 \cdot (c_w + d)$$
Punching shear stress:
$$\tau_v = \frac{V_{punch}}{b_0 \cdot d} \le k_s \cdot \tau_c$$
where $\tau_c = 0.25 \sqrt{f_{ck}}$ and $k_s = \min(0.5 + c_w/c_w, 1.0) = 1.0$.

---

## 5. Fully Solved Design Numerical Example

### Problem Statement
Design a Pad and Chimney foundation for a $400\text{ kV}$ Double-Circuit Type B Tension Tower leg.  
Geotechnical & Load Parameters:
- Maximum Factored Uplift: $T_u = 580.0\text{ kN}$
- Maximum Factored Compression: $C_u = 760.0\text{ kN}$
- Concurrent Factored Base Shear: $V_u = 95.0\text{ kN}$
- Soil: Medium-dense silty sand, Safe Bearing Capacity (SBC) $q_{safe} = 180\text{ kPa}$.
- Unit weight: $\gamma_{bulk} = 18.0\text{ kN/m}^3$, Angle of internal friction $\phi = 32^{\circ}$, Uplift frustum angle $\theta = 25^{\circ}$.
- Groundwater table is deep ($> 6\text{ m}$).
- Materials: Concrete M25 ($f_{ck} = 25\text{ MPa}$), Rebar Fe 500 ($f_y = 500\text{ MPa}$).

**Design Requirements:**
1. Determine foundation dimensions ($B, D, c_w$).
2. Verify geotechnical uplift safety factor.
3. Verify soil bearing pressure under compression.
4. Design chimney vertical reinforcement and shear ties.
5. Check two-way punching shear on the base pad.

### Step-by-Step Solution

#### Step 1: Foundation Geometry Selection
- Select square base pad width: $B = 2.60\text{ m}$
- Select pad thickness: $t_p = 0.45\text{ m}$ ($d \approx 450 - 60 = 390\text{ mm}$)
- Select square chimney size: $c_w = 0.60\text{ m} \times 0.60\text{ m}$
- Select foundation total depth: $D = 3.00\text{ m}$
- Height of chimney: $h_c = D - t_p + 0.30\text{ m (freeboard)} = 3.00 - 0.45 + 0.30 = 2.85\text{ m}$.
- Depth of soil above pad: $D_s = D - t_p = 3.00 - 0.45 = 2.55\text{ m}$.

#### Step 2: Geotechnical Uplift Verification
- Concrete Volume:
  $$V_{pad} = (2.60)^2 \cdot 0.45 = 6.76 \cdot 0.45 = 3.042\text{ m}^3$$
  $$V_{chimney} = (0.60)^2 \cdot 2.85 = 0.36 \cdot 2.85 = 1.026\text{ m}^3$$
  $$V_{conc,total} = 3.042 + 1.026 = 4.068\text{ m}^3$$
  $$W_{conc} = 4.068\text{ m}^3 \cdot 24.0\text{ kN/m}^3 = 97.63\text{ kN}$$
- Soil Frustum Volume ($\theta = 25^{\circ} \implies \tan 25^{\circ} = 0.4663$, $\tan^2 25^{\circ} = 0.2174$):
  $$D_s \cdot B^2 = 2.55 \cdot (2.60)^2 = 2.55 \cdot 6.76 = 17.238\text{ m}^3$$
  $$2 B D_s^2 \tan\theta = 2 \cdot 2.60 \cdot (2.55)^2 \cdot 0.4663 = 5.20 \cdot 6.5025 \cdot 0.4663 = 15.767\text{ m}^3$$
  $$\frac{4}{3} D_s^3 \tan^2\theta = 1.3333 \cdot (2.55)^3 \cdot 0.2174 = 1.3333 \cdot 16.581 \cdot 0.2174 = 4.807\text{ m}^3$$
  $$V_{soil,gross} = 17.238 + 15.767 + 4.807 = 37.812\text{ m}^3$$
  Deduct embedded chimney:
  $$V_{chimney,emb} = (0.60)^2 \cdot 2.55 = 0.918\text{ m}^3$$
  $$V_{soil,net} = 37.812 - 0.918 = 36.894\text{ m}^3$$
- Soil Weight:
  $$W_{soil} = 36.894\text{ m}^3 \cdot 18.0\text{ kN/m}^3 = 664.09\text{ kN}$$
- Total Ultimate Uplift Resistance:
  $$U_{ult} = W_{conc} + W_{soil} = 97.63 + 664.09 = 761.72\text{ kN}$$
- Factor of Safety against factored uplift $T_u = 580.0\text{ kN}$:
  $$\text{FoS} = \frac{761.72\text{ kN}}{580.0\text{ kN}} = \mathbf{1.313 \ge 1.20 \quad (SAFE)}$$

#### Step 3: Soil Bearing Pressure Verification under Compression
- Total downward load at pad base:
  $$P_{total} = C_u + W_{conc} + W_{soil\\_over\\_pad}$$
  $$W_{soil\\_over\\_pad} = [(2.60)^2 - (0.60)^2] \cdot 2.55 \cdot 18.0 = (6.76 - 0.36) \cdot 45.9 = 6.40 \cdot 45.9 = 293.76\text{ kN}$$
  $$P_{total} = 760.0 + 97.63 + 293.76 = 1151.39\text{ kN}$$
- Overturning Moment at base from shear $V_u = 95.0\text{ kN}$:
  $$M_{base} = V_u \cdot D = 95.0\text{ kN} \cdot 3.00\text{ m} = 285.0\text{ kN}\cdot\text{m}$$
- Eccentricity:
  $$e = \frac{M_{base}}{P_{total}} = \frac{285.0}{1151.39} = 0.2475\text{ m}$$
  $$B/6 = \frac{2.60}{6} = 0.4333\text{ m}$$
  Because $e = 0.2475\text{ m} \le B/6 = 0.4333\text{ m}$, full contact exists beneath the pad base.
- Maximum and Minimum Bearing Pressures:
  $$q_{max,min} = \frac{P_{total}}{B^2} \left(1 \pm \frac{6 e}{B}\right) = \frac{1151.39}{(2.60)^2} \left(1 \pm \frac{6 \cdot 0.2475}{2.60}\right) = 170.32 \cdot (1 \pm 0.5712)$$
  $$q_{max} = 170.32 \cdot 1.5712 = \mathbf{267.6\text{ kPa}}$$
  $$q_{min} = 170.32 \cdot 0.4288 = 73.0\text{ kPa}$$
- Bearing Capacity Check:
  Factored soil capacity $= 1.5 \cdot q_{safe} = 1.5 \cdot 180 = 270.0\text{ kPa}$.
  $$q_{max} = 267.6\text{ kPa} \le 270.0\text{ kPa} \quad (\mathbf{SAFE! \ Utilization = 99.1\%})$$

#### Step 4: Chimney Structural Reinforcement Design
The chimney is subjected to factored uplift $P_u = 580.0\text{ kN}$ and shear-induced moment $M_u$:
$$M_u = V_u \cdot h_c = 95.0\text{ kN} \cdot 2.85\text{ m} = 270.75\text{ kN}\cdot\text{m}$$
- Direct tension steel requirement:
  $$A_{st1} = \frac{P_u}{0.87 f_y} = \frac{580000\text{ N}}{0.87 \cdot 500\text{ N/mm}^2} = \frac{580000}{435} = 1333.3\text{ mm}^2$$
- Flexural tension steel requirement ($d_{eff} \approx 600 - 60 = 540\text{ mm}$):
  $$A_{st2} = \frac{M_u}{0.87 f_y \cdot 0.9 d_{eff}} = \frac{270.75 \times 10^6}{435 \cdot (0.9 \cdot 540)} = \frac{270.75 \times 10^6}{211410} = 1280.7\text{ mm}^2$$
- Total Tension Steel on critical face:
  $$A_{st,face} = \frac{1333.3}{4} + 1280.7 = 333.3 + 1280.7 = 1614.0\text{ mm}^2$$
- Total Chimney Steel (all 4 faces distributed):
  Provide **12 nos. 20 mm dia Fe 500 bars** ($A_{st,provided} = 12 \times 314 = 3768\text{ mm}^2$).
  Percentage of steel:
  $$p = \frac{3768}{(600)^2} \times 100 = \frac{3768}{360000} \times 100 = 1.05\% \ge 0.80\% \quad (\mathbf{SAFE})$$
- Shear Ties: Provide **8 mm dia 2-legged ties @ 150 mm c/c**.

#### Step 5: Check Two-Way Punching Shear on Base Pad
- Chimney face $c_w = 600\text{ mm}$, effective depth $d = 390\text{ mm}$.
- Punching perimeter at $d/2 = 195\text{ mm}$ from face:
  $$b_0 = 4 \cdot (c_w + d) = 4 \cdot (600 + 390) = 4 \cdot 990 = 3960\text{ mm}$$
- Punching area: $A_{punch} = (0.99)^2 = 0.9801\text{ m}^2$.
- Upward net soil reaction causing punching:
  $$V_{punch} = q_{max} \cdot (B^2 - A_{punch}) = 170.32 \cdot (6.76 - 0.9801) = 170.32 \cdot 5.78 = 984.4\text{ kN}$$
- Nominal Punching Shear Stress:
  $$\tau_v = \frac{V_{punch}}{b_0 \cdot d} = \frac{984400\text{ N}}{3960\text{ mm} \cdot 390\text{ mm}} = \frac{984400}{1544400} = 0.637\text{ N/mm}^2$$
- Permissible Punching Shear Stress per IS 456 (M25 concrete):
  $$\tau_{c,perm} = 0.25 \sqrt{f_{ck}} = 0.25 \sqrt{25} = 0.25 \cdot 5.0 = 1.25\text{ N/mm}^2$$
  $$\tau_v = 0.637\text{ N/mm}^2 \le \tau_{c,perm} = 1.25\text{ N/mm}^2 \quad (\mathbf{SAFE! \ FoS = 1.96})$$

---

## 6. Detail of Anchor Stub and Cleat Shear Connection
To transfer $P_u = 580\text{ kN}$ from the steel stub into the concrete chimney:
- Use stub profile matching tower leg: **ISA 150x150x12** (Fe 410, $F_y = 250\text{ MPa}$).
- Attach 4 pairs of **ISA 100x100x10 shear cleats** along the embedment length.
- Total cleat bearing area on concrete:
  $$A_{bearing} \ge \frac{P_u}{0.45 f_{ck}} = \frac{580000\text{ N}}{0.45 \cdot 25\text{ N/mm}^2} = \frac{580000}{11.25} = 51555\text{ mm}^2$$
- 4 pairs of $250\text{ mm}$ long cleats provide $A_{bearing} = 8 \times (100 \times 250) = 200,000\text{ mm}^2 \gg 51555\text{ mm}^2$, ensuring safe stress transfer.

---

## 7. Common Errors and Misconceptions
- **Error:** Placing horizontal pad reinforcement at the bottom only.
  *Correction:* During leg uplift, the base pad bends upward like an inverted cantilever. **Top reinforcement mat is mandatory** to resist negative bending moments.
- **Error:** Terminating vertical chimney rebars without adequate anchorage into the base pad.
  *Correction:* Rebars must bend horizontally into the base pad with $90^{\circ}$ hooks satisfying development length $L_d \approx 40-50 d_b$.

---

## 8. Interview Questions & Postgraduate Answers

### Q1: Why does IS 4091 mandate a chimney extension of at least 300 mm above natural ground level?
**Answer:** The structural tower leg is composed of structural steel angles connected via steel bolts. If the stub connection sits at or below ground level, it is subjected to water pooling, wet soil accumulation, agricultural fertilizers, and biological acidity, causing accelerated crevice corrosion of the leg steel. Extending the concrete chimney $+300\text{ mm}$ to $+500\text{ mm}$ above finished ground level elevates the structural steel stub above splash zones and pooling surface runoff. The top of the chimney is chamfered with a $15^{\circ}$ slope (coping) to ensure rainwater sheds away from the steel stub immediately.

---

## 9. Revision Summary
- Pad & Chimney foundations transfer uplift via soil frustum and compression via subgrade bearing.
- Chimneys are short columns under combined direct tension ($T_u$) and biaxial bending ($V_u h_c$).
- Two-way punching shear governs minimum pad thickness ($t_p$).
- Rebar detailing requires both bottom and top reinforcement mats in the pad footing.
