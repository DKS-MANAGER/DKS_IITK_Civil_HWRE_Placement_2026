# Structural Steel Member Design: Angle Buckling, IS 802 Formulations & Bolted Connections

> **Scope:** Design of hot-rolled structural steel angle members under axial compression and tension per IS 802 (Part 1 / Sec 2): 1992, slenderness ratio limits, eccentric connection reduction, net section rupture, and bolt shear/bearing checks `[STANDARD]` `[OFFICIAL]`.

---

## 1. Learning Objectives
- Master the governing compression buckling equations (parabolic and Rankine curves) of IS 802 (Part 1 / Sec 2): 1992.
- Quantify effective slenderness ratios ($\lambda_{eff}$) accounting for concentric vs. eccentric bolted end connections.
- Calculate net effective tensile area ($A_{net}$) for single angle tension members accounting for shear lag per IS 802 and IS 800:2007.
- Design high-tensile bolted connections (Grade 5.6 and 8.8) for shear, bearing, and block shear tear-out.

---

## 2. Engineering Fundamentals
Transmission line towers are fabricated almost exclusively from structural steel equal angles (e.g., E250 / Fe 410 or E350 / Fe 490 steel) conforming to IS 2062:
1. **Compressive Capacity:** Thin-walled angle sections are prone to flexural buckling about the minor principal axis ($z-z$) and torsional-flexural buckling. IS 802 defines permissible compressive stresses based on yield stress ($F_y$) and effective slenderness ($\lambda$).
2. **Tensile Capacity:** Governing modes include gross section yielding, net section rupture across bolt holes (incorporating shear lag), and block shear failure at end gussets.
3. **Bolted Connections:** Structural connections use black or galvanized bolts (IS 12427 / ISO 898-1: Grade 5.6 or 8.8) acting in single or double shear.

```
ANGLE BUCKLING AXES & CONNECTION:
             Y
             │
             │   x-x / y-y: Geometric Axes
             │   u-u / z-z: Principal Axes
             ├──────┐ t
             │      │
             │      │       ▲ u (Major Axis)
             │      │      /
             │      │     /
 ────────────┴──────┴────┼───────────► X
                         │   \
                         │    \
                         │     ▼ z (Minor Axis - Minimum Radius of Gyration r_z)
```

---

## 3. Physical Interpretation
Equal angles have their minimum radius of gyration ($r_z \approx 0.195 \cdot b$) along the minor principal axis $z-z$, which is inclined at $45^{\circ}$ to the angle legs. Under axial compression:
- A column buckled about $z-z$ deflects diagonally.
- However, when an angle leg is bolted flat against a gusset plate or tower leg, the connection restrains rotation about one geometric axis ($x-x$).
- Consequently, angle members buckle in a combined flexural-torsional mode that depends on the number of bolts in the end connection and whether the angle is connected by one leg or both legs.

---

## 4. Governing Equations

### A. Permissible Compressive Stress ($F_{cc}$) per IS 802 (Part 1 / Sec 2): 1992
The permissible compressive stress on gross section $F_{cc}$ ($\text{MPa}$) is governed by effective slenderness $\lambda = kL/r$:
1. **Short Column Region ($0 \le \lambda \le C_c$):**
   $$F_{cc} = \left[1 - 0.5 \left(\frac{\lambda}{C_c}\right)^2\right] \cdot \frac{F_y}{\gamma_m}$$
   where the transition slenderness $C_c = \pi \sqrt{\frac{2 E}{F_y}}$.  
   For Fe 410 steel ($F_y = 250\text{ MPa}$, $E = 2.0 \times 10^5\text{ MPa}$):
   $$C_c = \pi \sqrt{\frac{2 \cdot 2.0 \times 10^5}{250}} = \pi \sqrt{1600} = 40 \pi \approx 125.66 \approx 126$$
2. **Slender Column Region ($\lambda > C_c$):**
   $$F_{cc} = \frac{\pi^2 E}{\lambda^2 \cdot \gamma_m} \quad (\text{Euler Buckling Curve})$$
   where $\gamma_m$ is the material partial safety factor (IS 802 uses $\gamma_m = 1.0$ for ultimate load design, or $F_{cc}$ directly defines ultimate capacity $P_{ult} = F_{cc} \cdot A_{gross}$).

### B. Effective Slenderness Ratio ($\lambda_{eff}$) per IS 802
- For Leg Members (bolted in both legs, concentric):
  $$\lambda_{eff} = \frac{L}{r_v} \quad \text{or} \quad \frac{L}{r_x}$$
- For Single-Angle Web Bracings (connected by one leg with 2 or more bolts):
  $$\lambda_{eff} = 28 + 0.75 \left(\frac{L}{r}\right) \quad \left[\text{for } \frac{L}{r} \le 120\right]$$
  $$\lambda_{eff} = \frac{L}{r} \quad \left[\text{for } \frac{L}{r} > 120\right]$$
- For Single-Angle Web Bracings (connected by one leg with 1 single bolt):
  $$\lambda_{eff} = 60 + 0.80 \left(\frac{L}{r}\right)$$

### C. Maximum Permissible Slenderness Limits (IS 802 Table 5)
- Leg members and lower cross-arm compression chords: $\lambda_{max} \le 120$
- Web bracings carrying calculated compressive loads: $\lambda_{max} \le 200$
- Redundant / secondary bracings: $\lambda_{max} \le 250$
- Members carrying tension only: $\lambda_{max} \le 400$

### D. Tensile Net Effective Area ($A_{net}$) per IS 802 & IS 800:2007
For a single angle connected by one leg:
$$A_{net} = A_{connected\\_net} + k_t \cdot A_{unconnected}$$
where per IS 802:
$$k_t = \frac{3 A_{connected\\_net}}{3 A_{connected\\_net} + A_{unconnected}}$$
Alternatively per IS 800:2007 (Clause 6.4):
$$T_{dn} = \frac{0.9 A_{nc} f_u}{\gamma_{m1}} + \frac{\beta A_{go} f_y}{\gamma_{m0}}$$
where $\beta = 1.4 - 0.076 (w/t)(f_y/f_u)(b_s/L_c)$.

### E. Bolted Connection Capacities (Single Shear)
1. **Bolt Shear Capacity ($V_{dsb}$):**
   $$V_{dsb} = \frac{f_{ub}}{\sqrt{3} \cdot \gamma_{mb}} \cdot A_n$$
   where $A_n$ is net tensile stress area of bolt ($A_n \approx 0.78 \frac{\pi d^2}{4}$).
2. **Bearing Capacity on Steel Plate ($V_{dpb}$):**
   $$V_{dpb} = \frac{2.5 \cdot k_b \cdot d \cdot t \cdot f_u}{\gamma_{mb}}$$
   where $k_b = \min\left(\frac{e}{3 d_0}, \frac{p}{3 d_0} - 0.25, \frac{f_{ub}}{f_u}, 1.0\right)$.

---

## 5. Derivation and Assumptions
**Derivation of Transition Slenderness ($C_c$):**
In column stability theory, $C_c$ represents the slenderness ratio at which the theoretical elastic Euler buckling stress $\sigma_E = \frac{\pi^2 E}{\lambda^2}$ equals half the material yield stress ($F_y / 2$):
$$\frac{\pi^2 E}{C_c^2} = \frac{F_y}{2} \implies C_c^2 = \frac{2 \pi^2 E}{F_y} \implies C_c = \pi \sqrt{\frac{2 E}{F_y}}$$
For steel with $F_y = 250\text{ MPa}$ and $E = 2.0 \times 10^5\text{ MPa}$:
$$C_c = \pi \sqrt{\frac{4.0 \times 10^5}{250}} = \pi \sqrt{1600} = 40 \pi = 125.66$$
Columns with $\lambda \le C_c$ fail by inelastic squashing and local buckling governed by the parabolic curve. Columns with $\lambda > C_c$ buckle elastically.

---

## 6. Variable Definitions and SI Units
- $F_y$: Yield stress of steel ($\text{MPa}$ or $\text{N/mm}^2$)
- $F_{cc}$: Permissible/ultimate compressive stress ($\text{MPa}$)
- $\lambda$: Slenderness ratio ($L/r$) (dimensionless)
- $A_{gross}$: Gross cross-sectional area ($\text{mm}^2$)
- $A_{net}$: Net effective tensile area ($\text{mm}^2$)
- $d$: Nominal bolt shank diameter ($\text{mm}$)
- $d_0$: Bolt hole diameter ($d + 1.5\text{ mm}$ for $d \le 20\text{ mm}$, $d + 2.0\text{ mm}$ for $d > 20\text{ mm}$)
- $t$: Thickness of thinner connected steel angle leg ($\text{mm}$)
- $V_{dsb}$: Design shear strength of bolt ($\text{kN}$)
- $V_{dpb}$: Design bearing strength of bolt against plate ($\text{kN}$)

---

## 7. Member Sizing & Design Procedure
1. **Determine Factored Axial Force:** Extract $P_{comp}$ and $P_{tens}$ from governing load combinations.
2. **Select Trial Angle Profile:** Check gross area and minimum radius of gyration ($r_z, r_x$).
3. **Compute Effective Slenderness $\lambda_{eff}$:** Apply IS 802 connection equations based on bolt configuration. Verify $\lambda_{eff} \le \lambda_{limit}$.
4. **Evaluate Compressive Capacity:** Compute $F_{cc}$ from IS 802 parabolic or Euler formula. Sizing criterion:
   $$P_{cap} = F_{cc} \cdot A_{gross} \ge P_{comp}$$
5. **Evaluate Tensile Capacity:** Deduct bolt hole diameter ($d_0$) to calculate $A_{net}$. Sizing criterion:
   $$T_{cap} = F_y \cdot A_{net} \ge P_{tens}$$
6. **Design Bolted End Connection:** Determine number of bolts $n_{bolts} = \frac{P_{design}}{\min(V_{dsb}, V_{dpb})}$. Check pitch ($p \ge 2.5d$) and edge distance ($e \ge 1.5 d_0$).

---

## 8. Fully Solved Numerical Example

### Problem Statement
A diagonal web bracing member in a $400\text{ kV}$ tower carries a factored ultimate compressive load $P_{comp} = 85.0\text{ kN}$ and a tensile load $P_{tens} = 95.0\text{ kN}$.  
Unsupported length between panel nodes: $L = 2400\text{ mm}$.  
Steel grade: Fe 410 ($F_y = 250\text{ MPa}$, $E = 2.0 \times 10^5\text{ MPa}$).  
End connection: Bolted through one leg using M16 Grade 5.6 bolts ($d = 16\text{ mm}$, hole diameter $d_0 = 17.5\text{ mm}$) with $\ge 2$ bolts in line.

**Evaluate:**
1. Check adequacy of single angle section **ISA 75x75x6**.  
   (Section properties: $A = 866\text{ mm}^2$, $r_x = r_y = 23.0\text{ mm}$, $r_z = 14.6\text{ mm}$).
2. Determine required number of M16 Grade 5.6 bolts.

### Step-by-Step Solution

#### Step 1: Compute Slenderness Ratio ($\lambda$)
- Unsupported length $L = 2400\text{ mm}$.
- Minimum radius of gyration $r_z = 14.6\text{ mm}$.
- Basic geometric slenderness:
  $$\frac{L}{r} = \frac{2400}{14.6} = 164.38$$
- For single angle connected by one leg with $\ge 2$ bolts, since $L/r > 120$:
  $$\lambda_{eff} = \frac{L}{r} = 164.38$$
- Check permissible slenderness limit:
  $$\lambda_{eff} = 164.38 \le 200 \quad (\text{Complies with IS 802 Table 5!})$$

#### Step 2: Compute Compressive Capacity ($P_{cap}$)
- Transition slenderness $C_c = 126$.
- Because $\lambda_{eff} = 164.38 > C_c = 126$, the member falls in the **elastic Euler buckling region**:
  $$F_{cc} = \frac{\pi^2 E}{\lambda^2} = \frac{\pi^2 \cdot (2.0 \times 10^5\text{ MPa})}{(164.38)^2} = \frac{1.97392 \times 10^6}{27020.8} = 73.05\text{ MPa}$$
- Ultimate Compressive Capacity:
  $$P_{cap} = F_{cc} \cdot A_{gross} = 73.05\text{ N/mm}^2 \cdot 866\text{ mm}^2 = 63261\text{ N} = 63.26\text{ kN}$$
- **Capacity Check:**
  $$P_{cap} = 63.26\text{ kN} < P_{comp} = 85.0\text{ kN} \implies \text{FAIL (Inadequate in Compression!)}$$

#### Step 3: Redesign with Larger Profile (Try ISA 90x90x6)
- Properties of ISA 90x90x6: $A = 1047\text{ mm}^2$, $r_z = 17.5\text{ mm}$.
- Geometric slenderness:
  $$\frac{L}{r} = \frac{2400}{17.5} = 137.14$$
  $$\lambda_{eff} = 137.14 \le 200 \quad (\text{OK})$$
- Permissible compressive stress:
  $$F_{cc} = \frac{\pi^2 \cdot (2.0 \times 10^5)}{(137.14)^2} = \frac{1.97392 \times 10^6}{18807.4} = 104.95\text{ MPa}$$
- New Compressive Capacity:
  $$P_{cap} = 104.95\text{ N/mm}^2 \cdot 1047\text{ mm}^2 = 109882\text{ N} = 109.88\text{ kN}$$
  $$P_{cap} = 109.88\text{ kN} > P_{comp} = 85.0\text{ kN} \quad (\text{SAFE! Utilization } = 77.4\%)$$

#### Step 4: Check Tensile Capacity for ISA 90x90x6
- Connected leg: $90\text{ mm}$, thickness $t = 6\text{ mm}$, hole $d_0 = 17.5\text{ mm}$.
  $$A_{conn,net} = \left(90 - \frac{6}{2} - 17.5\right) \cdot 6 = (90 - 3 - 17.5) \cdot 6 = 69.5 \cdot 6 = 417.0\text{ mm}^2$$
- Unconnected outstanding leg:
  $$A_{unconn} = \left(90 - \frac{6}{2}\right) \cdot 6 = 87.0 \cdot 6 = 522.0\text{ mm}^2$$
- Shear lag reduction factor $k_t$:
  $$k_t = \frac{3 \cdot 417.0}{3 \cdot 417.0 + 522.0} = \frac{1251.0}{1251.0 + 522.0} = \frac{1251.0}{1773.0} = 0.7056$$
- Net effective tensile area:
  $$A_{net} = A_{conn,net} + k_t \cdot A_{unconn} = 417.0 + (0.7056 \cdot 522.0) = 417.0 + 368.3 = 785.3\text{ mm}^2$$
- Tension Capacity:
  $$T_{cap} = A_{net} \cdot F_y = 785.3\text{ mm}^2 \cdot 250\text{ N/mm}^2 = 196325\text{ N} = 196.3\\text{ kN}$$
  $$T_{cap} = 196.3\\text{ kN} > P_{tens} = 95.0\\text{ kN} \quad (\\text{SAFE!})$$

#### Step 5: Design M16 Grade 5.6 Bolted Connection
- Bolt ultimate strength: $f_{ub} = 500\text{ MPa}$. Plate strength: $f_u = 410\text{ MPa}$.
- Net tensile stress area of M16 bolt: $A_n = 157\text{ mm}^2$.
- Single Shear Capacity per bolt ($\gamma_{mb} = 1.25$):
  $$V_{dsb} = \frac{f_{ub}}{\sqrt{3} \cdot \gamma_{mb}} \cdot A_n = \frac{500}{\sqrt{3} \cdot 1.25} \cdot 157 = 230.94 \cdot 157 = 36257\text{ N} = 36.26\text{ kN}$$
- Bearing Capacity on $t = 6\text{ mm}$ angle leg ($k_b \approx 0.50$ for standard edge distances):
  $$V_{dpb} = \frac{2.5 \cdot k_b \cdot d \cdot t \cdot f_u}{\gamma_{mb}} = \frac{2.5 \cdot 0.50 \cdot 16 \cdot 6 \cdot 410}{1.25} = \frac{49200}{1.25} = 39360\text{ N} = 39.36\text{ kN}$$
- Bolt design value:
  $$V_{bolt} = \min(V_{dsb}, V_{dpb}) = 36.26\text{ kN}$$
- Number of M16 bolts required for $P_{tens} = 95.0\text{ kN}$:
  $$n = \frac{P_{tens}}{V_{bolt}} = \frac{95.0\text{ kN}}{36.26\text{ kN}} = 2.62 \implies \mathbf{3\text{ bolts}}$$

#### Step 6: Reasonableness Check
Using 3 M16 Grade 5.6 bolts gives total connection capacity $= 3 \times 36.26 = 108.78\text{ kN} > 95.0\text{ kN}$. Standard pitch $p = 50\text{ mm}$ ($> 2.5d = 40\text{ mm}$) and end distance $e = 30\text{ mm}$ ($> 1.5d_0 = 26.25\text{ mm}$) are fully verified.

---

## 9. Engineering Application
In transmission tower detailing, specifying high-tensile Grade 8.8 bolts instead of Grade 5.6 increases shear capacity by $60\%$, reducing the number of bolts per gusset connection from 4 to 2 or 3. This shortens gusset plate dimensions, significantly reducing tower dead weight and wind drag.

---

## 10. Code and Standard References
- **IS 802 (Part 1 / Sec 2): 1992:** Clause 6 (Permissible stresses), Table 5 (Slenderness limits), Clause 7 (Connections).
- **IS 800: 2007:** Clause 6.4 (Tension members), Clause 10 (Connections).
- **IS 12427: 2001:** Fasteners for transmission line towers - Specification.

---

## 11. Common Errors and Misconceptions
- **Error:** Calculating angle slenderness using $r_x$ or $r_y$ instead of $r_z$.
  *Correction:* For single angles without intermediate lateral bracing, buckling invariably occurs about the minor principal axis $z-z$. Using $r_x$ overestimates buckling capacity by up to $150\%$, leading to catastrophic member collapse.
- **Error:** Overlooking bolt tear-out / block shear when designing compact gusset plates.
  *Correction:* When high-strength bolts are spaced at minimum pitch, the failure mode often shifts from bolt shear to tensile rupture and shear yielding of the plate block (IS 800 Clause 6.4.1).

---

## 12. Interview Questions & Postgraduate Answers

### Q1: Why does IS 802 utilize different effective slenderness equations for single angles connected by one bolt versus two or more bolts?
**Answer:** A single-bolt connection provides zero rotational moment restraint in the plane of the connected leg. The angle acts as a true ball-and-socket pin joint with significant eccentric loading, amplifying out-of-plane deflections. The effective slenderness is heavily penalized ($\lambda_{eff} = 60 + 0.80 L/r$). By contrast, two or more bolts in a line create a rigid rotational clamp in the plane of the gusset plate. This in-plane rotational restraint partially counteracts the eccentric moment, significantly improving stability. IS 802 reflects this beneficial rotational stiffness by adopting a lower slenderness modification ($\lambda_{eff} = 28 + 0.75 L/r$).

### Q2: What is the 'shear lag effect' in single angle tension members, and how is it accounted for in design?
**Answer:** In a single angle connected by one leg, tensile force enters the member purely through the connected leg. The unconnected outstanding leg receives stress only through shear transfer across the corner heel. Consequently, stress is non-uniformly distributed across the cross-section: the connected leg experiences high tensile stress while the tips of the outstanding leg remain under-utilized. This phenomenon is known as **shear lag**. Both IS 802 (via factor $k_t$) and IS 800:2007 (via factor $\beta$) account for this by discounting the effective area of the outstanding leg, reducing the total effective tensile capacity by $15-30\%$.

---

## 13. Advanced Questions & Follow-Up Reasoning
**Scenario:** A transmission line tower leg member (ISA 200x200x16) requires splicing at a panel node.
- *Interviewer Follow-up:* How must the splice be detailed to ensure $100\%$ load transfer without inducing local buckling?
- *Engineering Defense:* Splicing a heavy angle leg requires:
  1. An outer angle splice and an inner angle splice plate to sandwich both legs in **double shear**, doubling bolt capacity and eliminating eccentric bending.
  2. The inner splice plate must have its heel chamfered/planed to snugly fit the root radius of the main angle.
  3. Splice bolts must carry $100\%$ of the maximum design leg compression ($C_{max}$) and uplift ($T_{max}$), plus a mandatory minimum of $10\%$ excess capacity to account for non-uniform load distribution between splice plates.

---

## 14. Revision Summary
- Permissible compressive stress $F_{cc}$ is governed by parabolic curve ($\lambda \le C_c$) or Euler curve ($\lambda > C_c$).
- Minor principal axis $r_z$ governs angle buckling.
- Effective slenderness equations per IS 802 account for end bolt fixity and eccentricity.
- Net tensile capacity must be reduced for shear lag on the unconnected leg.
