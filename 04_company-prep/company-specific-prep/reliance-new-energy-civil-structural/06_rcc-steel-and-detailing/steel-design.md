# Structural Steel Design & Bolted Connection Mechanics (IS 800:2007)

> **Scope:** Advanced structural steel angle mechanics, net section rupture with staggered bolt pitch, block shear tear-out failure per IS 800:2007 Clause 6.4, high-tensile bolted connection detailing, single-angle eccentricity effects, and comparison with IS 802:1995 `[STANDARD]` `[OFFICIAL]`.

---

## 1. Learning Objectives
- Derive the mathematical formula for net section rupture area with staggered bolt pitch ($s^2 / 4g$ path correction).
- Formulate and compare the two governing block shear failure mechanisms per IS 800:2007 Clause 6.4.1.
- Quantify the structural capacity of bolted connections under combined double-shear, plate bearing, and tear-out limit states.
- Analyze single-angle connection eccentricities and shear lag factors per IS 800 Clause 6.3.3.
- Solve an exhaustive numerical problem verifying gross yielding, net rupture, block shear, and bolt shear/bearing.

---

## 2. Engineering Fundamentals
Structural steel lattice transmission towers are composed predominantly of hot-rolled equal angle profiles (ISA) connected at panel joints via gusset plates and mechanical bolts:
1. **Shear Lag in Angle Tension Members:** When an angle member is connected through only one of its legs (the standard detailing in transmission towers), the connected leg carries the load directly into the gusset, while the unconnected outstanding leg receives load indirectly via in-plane shear. This non-uniform stress distribution is termed **shear lag**, which reduces the effective tensile rupture capacity of the outstanding leg.
2. **Staggered Bolt Pitching:** To maximize joint compactness and prevent wide gusset plates, bolts are arranged in a zig-zag staggered pattern along the angle leg. This creates inclined rupture paths across adjacent gauge lines.
3. **Block Shear Failure:** In compact, highly loaded end connections, failure can occur not by tensile rupture across the member, but by the physical tearing out of a localized block of steel bounded by the bolt hole line and the plate edge.

```
STAGGERED BOLT HOLE GEOMETRY:
      Load Axis (Tensile Pull P) ──►
      ─────────────────────────────────────────────────────────────
          │        s (Pitch)      │
          ├───────────────►       │
          ● Bolt 1                │
          │                       │ g (Gauge Distance)
          │               ● Bolt 2│
          │                       │
          ● Bolt 3        │       │
      ─────────────────────────────────────────────────────────────
      Path A-B-C: Straight Chain (Rupture along cross-section)
      Path A-B-D-E: Staggered Zig-Zag Chain (Benefits from +s^2/4g extension)
```

---

## 3. Governing Code Formulations & Mathematical Derivations

### A. Derivation of the Staggered Pitch Net Width Formula ($s^2 / 4g$)
Consider a plate of width $B$ and thickness $t$ subjected to axial tension.
When fracture propagates along an inclined path between two bolt holes separated by longitudinal pitch $s$ and transverse gauge $g$:
- Inclined Path Length: $L_{inc} = \sqrt{s^2 + g^2} = g \sqrt{1 + \left(\frac{s}{g}\right)^2}$.
- Using binomial expansion $\sqrt{1 + u} \approx 1 + \frac{u}{2}$:
  $$L_{inc} \approx g \left[1 + \frac{s^2}{2 g^2}\right] = g + \frac{s^2}{2 g}$$
- Because the stress vector acts parallel to the load, the normal tensile stress acting across the inclined surface is reduced by $\cos^2\theta$, while shear stress acts along the incline.
- Applying empirical fracture calibration (Cochrane, 1922; adopted by AISC and IS 800):
  The net effective path width contribution of the inclined segment is taken as:
  $$w_{eff} = g + \frac{s^2}{4 g}$$
- For a failure path traversing $n$ bolt holes of diameter $d_0$ and $m$ staggered pitch steps:
  $$B_{net} = B - n \cdot d_0 + \sum_{i=1}^m \frac{s_i^2}{4 g_i}$$
  $$A_{net} = B_{net} \cdot t = \left(B - n \cdot d_0 + \sum \frac{s_i^2}{4 g_i}\right) \cdot t$$

---

### B. Single-Angle Net Tensile Rupture per IS 800:2007 Clause 6.3.3
The design tensile strength governed by net section rupture ($T_{dn}$) of an angle connected through one leg:
$$T_{dn} = \frac{0.9 \cdot A_{nc} \cdot f_u}{\gamma_{m1}} + \frac{\beta \cdot A_{go} \cdot f_y}{\gamma_{m0}}$$
where:
- $A_{nc}$: Net area of the connected leg $= (w_c - t - d_0) \cdot t$.
- $A_{go}$: Gross area of the outstanding leg $= (w_o - t/2) \cdot t$.
- $\gamma_{m0} = 1.10$, $\gamma_{m1} = 1.25$ (Partial safety factors per Table 5).
- $\beta$: Shear lag modification factor:
  $$\beta = 1.4 - 0.076 \left(\frac{w}{t}\right) \left(\frac{f_y}{f_u}\right) \left(\frac{b_s}{L_c}\right)$$
  subject to the statutory limits:
  $$0.70 \le \beta \le \frac{f_u \cdot \gamma_{m0}}{f_y \cdot \gamma_{m1}} = \frac{410 \cdot 1.10}{250 \cdot 1.25} = 1.443$$
  where:
  - $w$: Outstanding leg width ($\text{mm}$).
  - $b_s$: Shear lag width $= w + w_1 - t$ (for bolted connection).
  - $L_c$: Length of connection between end bolts along load axis ($\text{mm}$).

---

### C. Block Shear Failure Formulation (Clause 6.4.1)
Block shear strength $T_{db}$ of a bolted connection is the smaller of:
1. **Shear Yielding along longitudinal path $+$ Tensile Rupture across transverse path:**
   $$T_{db1} = \frac{A_{vg} \cdot f_y}{\sqrt{3} \cdot \gamma_{m0}} + \frac{0.9 \cdot A_{tn} \cdot f_u}{\gamma_{m1}}$$
2. **Shear Rupture along longitudinal path $+$ Tensile Yielding across transverse path:**
   $$T_{db2} = \frac{0.9 \cdot A_{vn} \cdot f_u}{\sqrt{3} \cdot \gamma_{m1}} + \frac{A_{tg} \cdot f_y}{\gamma_{m0}}$$
where:
- $A_{vg}, A_{vn}$: Gross and net areas in shear along the bolt line parallel to force ($\text{mm}^2$).
- $A_{tg}, A_{tn}$: Gross and net areas in tension across the transverse line perpendicular to force ($\text{mm}^2$).

---

### D. High-Strength Bolted Joint Capacities (Clause 10.3)
1. **Bolt Shear Capacity ($V_{dsb}$ per shear plane):**
   $$V_{dsb} = \frac{f_{ub}}{\sqrt{3} \cdot \gamma_{mb}} \cdot (n_n A_{nb} + n_s A_{sb})$$
   where $f_{ub}$ is ultimate tensile strength of bolt ($400\text{ MPa}$ for Gr 4.6, $500\text{ MPa}$ for Gr 5.6, $800\text{ MPa}$ for Gr 8.8), $\gamma_{mb} = 1.25$.
   Net tensile area of threaded bolt: $A_{nb} \approx 0.78 \cdot \frac{\pi d^2}{4}$.
2. **Bolt Bearing Capacity on Plate ($V_{dpb}$):**
   $$V_{dpb} = \frac{2.5 \cdot k_b \cdot d \cdot t \cdot f_u}{\gamma_{mb}}$$
   where $k_b$ is the smallest of:
   $$k_b = \min\left(\frac{e}{3 d_0}, \frac{p}{3 d_0} - 0.25, \frac{f_{ub}}{f_u}, 1.0\right)$$
   where $e$ is end distance, $p$ is pitch, $d_0$ is hole diameter.

---

## 4. Fully Worked Steel Design Numerical Problem

### Problem Statement
Design and verify the structural capacity of a critical diagonal web tension member connection in a $400\text{ kV}$ Double-Circuit heavy angle tower.  
Design Parameters:
- Factored Tensile Load Demand: $T_u = 320.0\text{ kN}$.
- Steel Grade: Fe 410 ($f_y = 250\text{ MPa}, f_u = 410\text{ MPa}, E = 2.0 \times 10^5\text{ MPa}$).
- Selected Angle Profile: Single Angle **ISA 100x100x10**:
  - Gross Area: $A_g = 1903\text{ mm}^2 = 19.03\text{ cm}^2$.
  - Leg thickness: $t = 10.0\text{ mm}$, Leg width: $B = 100\text{ mm}$.
- Gusset Plate: Thickness $t_g = 12.0\text{ mm}$ (Fe 410 steel).
- Fasteners: **M20 Grade 5.6 bolts** ($d = 20\text{ mm}, f_{ub} = 500\text{ MPa}, f_{yb} = 300\text{ MPa}$):
  - Standard clearance hole: $d_0 = 20 + 2.0 = 22.0\text{ mm}$.
  - Connection Pattern: 5 nos. M20 bolts arranged in a 2-line staggered pattern:
    - Pitch: $s = 60\text{ mm}$.
    - Gauge distance between bolt lines: $g = 45\text{ mm}$.
    - Edge distance to sheared plate edge: $e_1 = 40\text{ mm}$.
    - End distance to cut angle end: $e_2 = 45\text{ mm}$.
    - Connection length between outer bolts: $L_c = 4 \times 60 = 240\text{ mm}$.

**Perform:**
1. Check gross section yielding capacity ($T_{dg}$).
2. Check bolt shear capacity and plate bearing capacity.
3. Check net section tensile rupture capacity ($T_{dn}$) with staggered pitch path analysis.
4. Check block shear tear-out capacity ($T_{db1}$ and $T_{db2}$).
5. Determine governing connection capacity and utilization ratio.

---

### Step-by-Step Solution

#### Step 1: Gross Section Tensile Yielding Capacity ($T_{dg}$)
Per IS 800:2007 Clause 6.2:
$$T_{dg} = \frac{A_g \cdot f_y}{\gamma_{m0}} = \frac{1903\text{ mm}^2 \cdot 250\text{ N/mm}^2}{1.10} = \frac{475,750\text{ N}}{1.10} = 432,500\text{ N} = \mathbf{432.50\text{ kN}}$$
$$\text{Demand Check: } \frac{T_u}{T_{dg}} = \frac{320.0\text{ kN}}{432.5\text{ kN}} = \mathbf{74.0\% \le 100\% \quad (SAFE)}$$

---

#### Step 2: Bolt Shear and Bearing Capacities (M20 Grade 5.6)
For M20 bolt: $d = 20\text{ mm}$, Nominal shank area $A_{sb} = \frac{\pi}{4}(20)^2 = 314.16\text{ mm}^2$.  
Net tensile stress area: $A_{nb} = 0.78 \times 314.16 = \mathbf{245.0\text{ mm}^2}$.  
1. **Bolt Shear Capacity ($V_{dsb}$ in single shear, threads in shear plane):**
   $$V_{dsb} = \frac{f_{ub}}{\sqrt{3} \cdot \gamma_{mb}} \cdot A_{nb} = \frac{500\text{ N/mm}^2}{\sqrt{3} \cdot 1.25} \cdot 245.0\text{ mm}^2 = \frac{500}{2.165} \cdot 245.0 = 230.94 \cdot 245.0 = 56,580\text{ N} = \mathbf{56.58\text{ kN}}$$
2. **Bolt Bearing Capacity on Plate ($V_{dpb}$):**
   Governing plate thickness: $\min(t_{angle}, t_{gusset}) = \min(10.0, 12.0) = \mathbf{10.0\text{ mm}}$.
   - Compute $k_b$ parameter:
     $$\frac{e_2}{3 d_0} = \frac{45}{3 \cdot 22} = \frac{45}{66} = 0.682$$
     $$\frac{s}{3 d_0} - 0.25 = \frac{60}{66} - 0.25 = 0.909 - 0.25 = 0.659$$
     $$\frac{f_{ub}}{f_u} = \frac{500}{410} = 1.22$$
     $$k_b = \min(0.682, 0.659, 1.22, 1.0) = \mathbf{0.659}$$
   - Bearing capacity:
     $$V_{dpb} = \frac{2.5 \cdot k_b \cdot d \cdot t \cdot f_u}{\gamma_{mb}} = \frac{2.5 \cdot 0.659 \cdot 20\text{ mm} \cdot 10\text{ mm} \cdot 410\text{ N/mm}^2}{1.25}$$
     $$V_{dpb} = \frac{2.5 \cdot 0.659 \cdot 200 \cdot 410}{1.25} = \frac{135,095}{1.25} = 108,076\text{ N} = \mathbf{108.08\text{ kN}}$$
3. **Bolt Value:**
   $$V_{bolt} = \min(V_{dsb}, V_{dpb}) = \min(56.58, 108.08) = \mathbf{56.58\text{ kN (Governed by Bolt Shear)}}$$
4. **Total Capacity of 5 Bolts:**
   $$P_{bolts} = 5 \cdot 56.58\text{ kN} = \mathbf{282.90\text{ kN}}$$
   *Evaluation:* $282.90\text{ kN} < T_u = 320.0\text{ kN}$ ($\text{Utilization} = 113.1\% \implies \text{Deficient!}$).  
   *Correction:* Increase bolt count to **6 nos. M20 Grade 5.6 bolts** (or upgrade to Grade 8.8 bolts):
   For 6 nos. Grade 5.6 bolts:
   $$P_{bolts} = 6 \cdot 56.58\text{ kN} = \mathbf{339.48\text{ kN}} > 320.0\text{ kN} \quad (\mathbf{SAFE! \ Utilization = 94.3\%})$$

---

#### Step 3: Net Section Rupture Capacity with Staggered Pitch ($T_{dn}$)
For ISA 100x100x10 with 6 bolts in staggered pitch ($s = 60\text{ mm}, g = 45\text{ mm}$):
- Connected leg width $w_c = 100\text{ mm}$, Outstanding leg width $w_o = 100\text{ mm}$.
- Thickness $t = 10\text{ mm}$, Hole diameter $d_0 = 22\text{ mm}$.
- **Net Area of Connected Leg ($A_{nc}$):**
  Staggered failure chain traverses 2 bolt holes across gauge $g = 45\text{ mm}$:
  $$B_{net} = w_c - \frac{t}{2} - 2 \cdot d_0 + \frac{s^2}{4 g} = 100 - 5 - 2(22) + \frac{(60)^2}{4 \cdot 45}$$
  $$B_{net} = 95 - 44 + \frac{3600}{180} = 51 + 20.0 = \mathbf{71.0\text{ mm}}$$
  *(Note: The staggered pitch provides a $+20.0\text{ mm}$ gauge extension bonus!).*
  $$A_{nc} = B_{net} \cdot t = 71.0\text{ mm} \cdot 10.0\text{ mm} = \mathbf{710.0\text{ mm}^2}$$
- **Gross Area of Outstanding Leg ($A_{go}$):**
  $$A_{go} = \left(w_o - \frac{t}{2}\right) \cdot t = (100 - 5) \cdot 10 = 95 \cdot 10 = \mathbf{950.0\text{ mm}^2}$$
- **Shear Lag Factor ($\beta$ per Clause 6.3.3):**
  $$b_s = w_o + g_1 - t = 100 + 55 - 10 = \mathbf{145\text{ mm}}$$
  $$L_c = 5 \text{ pitches} \times 60\text{ mm} = \mathbf{300\text{ mm}}$$
  $$\beta = 1.4 - 0.076 \left(\frac{w_o}{t}\right) \left(\frac{f_y}{f_u}\right) \left(\frac{b_s}{L_c}\right) = 1.4 - 0.076 \left(\frac{100}{10}\right) \left(\frac{250}{410}\right) \left(\frac{145}{300}\right)$$
  $$\beta = 1.4 - 0.076 \cdot (10.0) \cdot (0.6098) \cdot (0.4833) = 1.4 - 0.2240 = \mathbf{1.176}$$
  Limits check: $0.70 \le 1.176 \le 1.443$ ($\mathbf{VALID}$).
- **Net Section Rupture Strength ($T_{dn}$):**
  $$T_{dn} = \frac{0.9 \cdot A_{nc} \cdot f_u}{\gamma_{m1}} + \frac{\beta \cdot A_{go} \cdot f_y}{\gamma_{m0}}$$
  $$\text{Connected Term} = \frac{0.9 \cdot 710.0 \cdot 410}{1.25} = \frac{261,990}{1.25} = 209,592\text{ N} = 209.59\text{ kN}$$
  $$\text{Outstanding Term} = \frac{1.176 \cdot 950.0 \cdot 250}{1.10} = \frac{279,300}{1.10} = 253,909\text{ N} = 253.91\text{ kN}$$
  $$T_{dn} = 209.59 + 253.91 = \mathbf{463.50\text{ kN}}$$
  $$\text{Rupture Demand Check: } \frac{T_u}{T_{dn}} = \frac{320.0\text{ kN}}{463.5\text{ kN}} = \mathbf{69.0\% \le 100\% \quad (SAFE)}$$

---

#### Step 4: Block Shear Tear-Out Capacity ($T_{db}$) per Clause 6.4.1
The block shear failure path tears along the longitudinal bolt line in shear and across the transverse gauge to the angle edge in tension:
- Shear Path Length: $L_{shear} = L_c + e_2 = 300 + 45 = \mathbf{345\text{ mm}}$.
- Tension Path Length: $L_{tens} = w_c - g_1 = 100 - 55 = \mathbf{45\text{ mm}}$.
- Shear Areas:
  $$A_{vg} = L_{shear} \cdot t = 345\text{ mm} \cdot 10\text{ mm} = \mathbf{3450\text{ mm}^2}$$
  $$A_{vn} = [L_{shear} - (N - 0.5) d_0] \cdot t = [345 - (6 - 0.5)(22)] \cdot 10 = [345 - 121] \cdot 10 = 224 \cdot 10 = \mathbf{2240\text{ mm}^2}$$
- Tension Areas:
  $$A_{tg} = L_{tens} \cdot t = 45\text{ mm} \cdot 10\text{ mm} = \mathbf{450\text{ mm}^2}$$
  $$A_{tn} = (L_{tens} - 0.5 d_0) \cdot t = [45 - 0.5(22)] \cdot 10 = [45 - 11] \cdot 10 = 34 \cdot 10 = \mathbf{340\text{ mm}^2}$$
- **Block Shear Formula 1 ($T_{db1}$ - Shear Yielding $+$ Tensile Rupture):**
  $$T_{db1} = \frac{A_{vg} \cdot f_y}{\sqrt{3} \cdot \gamma_{m0}} + \frac{0.9 \cdot A_{tn} \cdot f_u}{\gamma_{m1}} = \frac{3450 \cdot 250}{\sqrt{3} \cdot 1.10} + \frac{0.9 \cdot 340 \cdot 410}{1.25}$$
  $$T_{db1} = \frac{862,500}{1.9053} + \frac{125,460}{1.25} = 452,694 + 100,368 = 553,062\text{ N} = \mathbf{553.06\text{ kN}}$$
- **Block Shear Formula 2 ($T_{db2}$ - Shear Rupture $+$ Tensile Yielding):**
  $$T_{db2} = \frac{0.9 \cdot A_{vn} \cdot f_u}{\sqrt{3} \cdot \gamma_{m1}} + \frac{A_{tg} \cdot f_y}{\gamma_{m0}} = \frac{0.9 \cdot 2240 \cdot 410}{\sqrt{3} \cdot 1.25} + \frac{450 \cdot 250}{1.10}$$
  $$T_{db2} = \frac{826,560}{2.1651} + \frac{112,500}{1.10} = 381,772 + 102,273 = 484,045\text{ N} = \mathbf{484.05\text{ kN}}$$
- **Governing Block Shear Capacity:**
  $$T_{db} = \min(T_{db1}, T_{db2}) = \min(553.06, 484.05) = \mathbf{484.05\text{ kN}}$$
  $$\text{Block Shear Demand Check: } \frac{T_u}{T_{db}} = \frac{320.0\text{ kN}}{484.05\text{ kN}} = \mathbf{66.1\% \le 100\% \quad (SAFE)}$$

---

### Step 5: Summary of Structural Connection Capacities

| Failure Mode | Governing Code Clause | Calculated Capacity (kN) | Design Load $T_u$ (kN) | Utilization Ratio | Status |
|---|---|---|---|---|---|
| **Gross Section Yielding ($T_{dg}$)** | IS 800 Cl. 6.2 | 432.50 | 320.0 | $74.0\%$ | **SAFE** |
| **Bolt Shear / Bearing (6 nos. M20 Gr 5.6)**| IS 800 Cl. 10.3 | 339.48 | 320.0 | $94.3\%$ | **SAFE (GOVERNING)**|
| **Net Section Rupture ($T_{dn}$)** | IS 800 Cl. 6.3.3 | 463.50 | 320.0 | $69.0\%$ | **SAFE** |
| **Block Shear Tear-Out ($T_{db}$)** | IS 800 Cl. 6.4.1 | 484.05 | 320.0 | $66.1\%$ | **SAFE** |

**Conclusion:** The connection is governed by **bolt shear capacity** ($339.5\text{ kN}$ with $94.3\%$ utilization), which provides a ductile, visible warning mechanism before brittle net plate rupture or block shear failure can occur.

---

## 5. Postgraduate Interview Questions & Model Answers

### Q1: Why does IS 800:2007 specify two separate equations for block shear failure, and which failure mode typically governs in single angle connections?
**Answer:** Block shear failure involves simultaneous fracture along two mutually perpendicular planes: a longitudinal shear plane parallel to the force and a transverse tension plane perpendicular to the force. Because tensile rupture strain ($\approx 15-20\%$) and shear yielding strain ($\approx 2-3\%$) are fundamentally incompatible, both planes cannot reach their peak ultimate strengths simultaneously. IS 800:2007 provides two bound equations:
1. Equation 1 ($T_{db1}$) models **shear yielding** along the long shear plane combined with **tensile rupture** across the short transverse tension plane.
2. Equation 2 ($T_{db2}$) models **shear rupture** along the long shear plane combined with **tensile yielding** across the transverse plane.
In transmission angle connections with long bolt chains ($L_c \ge 4-6\text{ bolts}$), the shear path is long relative to the short transverse edge distance. Consequently, shear rupture governs before significant tensile yield can develop, making **Equation 2 ($T_{db2}$)** the governing block shear capacity in over $85\%$ of practical angle gusset connections.

### Q2: What is the primary difference in angle member design philosophy between IS 800:2007 and IS 802:1995?
**Answer:** The primary differences stem from structural idealization and calibration pedigree:
1. **Design Method:** IS 800:2007 is based on the **Limit State Method (LSM)** with partial material safety factors ($\gamma_{m0} = 1.10, \gamma_{m1} = 1.25$) applied to characteristic loads factored by $1.50$. In contrast, IS 802 (Part 1 / Sec 2): 1992 uses the **Ultimate Strength Method (USM)** where the tower is analyzed under ultimate factored loads ($FoS = 1.0$), and member stresses are compared directly against empirical ultimate buckling curves calibrated against full-scale destructive tower tests.
2. **Effective Slenderness ($\lambda_{eff}$):** IS 800 utilizes the Perry-Robertson column buckling curves ($a, b, c, d$) with initial imperfections ($\alpha$). IS 802 uses specialized linear/parabolic modifications ($\lambda_{eff} = 28 + 0.75 L/r$ or $60 + 0.80 L/r$) that explicitly capture the rotational and torsional restraints provided by adjoining web bracings and bolted flange connections in space trusses.

---

## 6. Revision Summary
- Net section rupture with staggered pitch incorporates the Cochrane path extension bonus: $+s^2 / 4g$.
- Block shear capacity is the minimum of shear yield $+$ tension rupture ($T_{db1}$) and shear rupture $+$ tension yield ($T_{db2}$).
- High-strength bolts (Grade 5.6 / 8.8) prevent excessive joint lengths and eliminate block shear vulnerability.
- Connections should be detailed such that bolt shear governs before sudden, non-ductile net section rupture.
