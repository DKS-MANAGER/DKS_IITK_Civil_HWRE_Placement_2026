# Transmission Tower Classifications, Geometry & Structural Behavior

> **Scope:** Structural configurations of self-supporting lattice transmission towers, classification by line deviation angle (Types A, B, C, D), load paths from cross-arms to foundations, and body/leg extension mechanics `[STANDARD]` `[TEXTBOOK]`.

---

## 1. Learning Objectives
- Classify transmission towers into suspension, tension/angle, and dead-end/terminal structures per IS 802 and CBIP manuals.
- Formulate the 3D vector load decomposition at conductor wire attachment points.
- Analyze the structural mechanics of body extensions and unequal leg extensions for hillside spotting.
- Evaluate the comparative efficiency of barrel, waist, and cross-arm bracing systems under combined torsion and transverse shear.

---

## 2. Engineering Fundamentals
Overhead transmission lines follow defined alignments over varied terrain. Changes in alignment require towers capable of resisting severe line deviation tensions:

| Tower Type | Standard Class | Angle of Deviation | Conductor Support Mode | Primary Governing Load Case | Typical Weight Factor |
|---|---|---|---|---|:---:|
| **Type A** | Tangent / Suspension | $0^{\circ} - 2^{\circ}$ | Suspension (I or V string) | Transverse wind on span + vertical ice/weight | $1.0\times$ (Baseline) |
| **Type B** | Light Angle / Tension | $2^{\circ} - 15^{\circ}$ | Tension / Strain string | Transverse wind + deviation tension resultant | $1.4\times - 1.6\times$ |
| **Type C** | Medium Angle / Tension | $15^{\circ} - 30^{\circ}$ | Tension / Strain string | Transverse wind + deviation tension resultant | $1.8\times - 2.2\times$ |
| **Type D** | Heavy Angle / Dead-End | $30^{\circ} - 60^{\circ}$ & Terminal | Tension / Strain string | Full dead-end longitudinal tension + wind | $2.5\times - 3.2\times$ |

```
TOWER ANATOMY (400 kV Double Circuit Lattice Tower):
                     ▲ Groundwire Peak (Peak cross-arm)
                    / \
                   /   \
            ───────┼───┼─────── Top Cross-Arm (Phase A1 / A2)
                  /     \
                 /       \
          ───────┼───────┼─────── Middle Cross-Arm (Phase B1 / B2)
                /         \
               /           \
        ───────┼───────────┼─────── Bottom Cross-Arm (Phase C1 / C2)
              /             \
             /    Cage       \
            /   (Square)      \
           ├───────────────────┤ Tower Waist
           │                   │
           │      Body         │ (Tapered 4-Leg Trunk)
           │                   │
           ├───────────────────┤ Ground Level / Foundation Stub
          /│\                 /│\
         / │ \               / │ \  Leg Extensions (±3m, ±6m, ±9m)
       ─┴──┴──┴─────────────┴──┴──┴─ Foundation Footings
```

---

## 3. Physical Interpretation
A self-supporting transmission tower is an externally determinate, internally indeterminate 3D cantilever space truss:
1. **Vertical Load Path:** Conductor dead weight, insulator weight, ice, and erector loads act downwards at the cross-arm tips. These loads transfer into the tower body via diagonal cross-arm bracings, placing tower legs in uniform axial compression.
2. **Transverse Load Path:** Wind forces acting on conductors and tower body create a base shear $V_T$ and an overturning moment $M_T = \sum F_{Ti} h_i$. This moment is resolved into a force couple on the tower legs: compression on the leeward legs ($+C$) and uplift tension on the windward legs ($-T$).
3. **Longitudinal Load Path:** Unbalanced conductor tensions (e.g., broken wires or longitudinal wind) create overturning moment in the line direction and an intense torsional torque about the vertical tower axis ($T_z = F_L \cdot d_{arm}$). The square tower waist and horizontal plan diaphragms must carry this torque via torsional shear flow.

---

## 4. Governing Equations

### A. Transverse Tension Resultant Force Vector
When a transmission line deviates by an angle $\theta$, the continuous horizontal tension $T_h$ in the conductor imparts a transverse mechanical component $F_{trans}$ into the cross-arm:
$$F_{trans} = 2 \cdot T_h \cdot \sin\left(\frac{\theta}{2}\right)$$
For small angles $\theta$ (in radians), $F_{trans} \approx T_h \cdot \theta$.

### B. Tower Leg Reactions from Overturning & Base Shear
For a square base tower with leg center-to-center spacing $B$ at the base, under resultant transverse moment $M_T$ and longitudinal moment $M_L$, with total factored vertical gravity load $P_V$:
$$R_{leg} = \frac{P_V}{4} \pm \frac{M_T}{2 B} \pm \frac{M_L}{2 B}$$
- **Maximum Leg Compression:**
  $$C_{max} = \frac{P_V}{4} + \frac{M_T}{2 B} + \frac{M_L}{2 B}$$
- **Maximum Leg Uplift (Tension):**
  $$T_{max} = -\frac{P_V}{4} + \frac{M_T}{2 B} + \frac{M_L}{2 B}$$
*(Note: For diagonal wind at $45^{\circ}$, the lever arm is $B / \sqrt{2}$, resulting in $R_{leg} = \frac{P_V}{4} \pm \frac{M_{diag}}{B \sqrt{2}}$).*

---

## 5. Derivation and Assumptions
**Derivation of Leg Reaction under Biaxial Moment:**
Consider a four-legged tower with legs placed symmetrically at $(\pm B/2, \pm B/2)$. Under pure axial load $P_V$ and moments $M_x, M_y$:
$$\sigma(x,y) = \frac{P_V}{A_{total}} + \frac{M_x \cdot y}{I_x} + \frac{M_y \cdot x}{I_y}$$
Treating the legs as four discrete concentrated areas $A_{leg}$:
$$I_x = \sum A_{leg} y_i^2 = 4 A_{leg} \left(\frac{B}{2}\right)^2 = A_{leg} B^2$$
$$R_i = \sigma_i A_{leg} = \frac{P_V}{4} + \frac{M_x (\pm B/2) A_{leg}}{A_{leg} B^2} + \frac{M_y (\pm B/2) A_{leg}}{A_{leg} B^2} = \frac{P_V}{4} \pm \frac{M_x}{2 B} \pm \frac{M_y}{2 B}$$
**Assumptions:**
1. Tower foundation stubs provide rigid pin or fixed boundaries at the footing level.
2. The tower base plane remains plane after deformation (rigid diaphragm assumption).
3. Tower members carry primary axial loads; secondary bending due to joint eccentricity is checked independently per IS 802.

---

## 6. Variable Definitions and SI Units
- $T_h$: Horizontal conductor tension ($\text{N}$ or $\text{kN}$)
- $\theta$: Line deviation angle (degrees or radians)
- $B$: Tower base width between leg centerlines ($\text{m}$)
- $P_V$: Total vertical vertical load on tower (including self-weight) ($\text{kN}$)
- $M_T$: Overturning moment due to transverse loads ($\text{kN}\cdot\text{m}$)
- $M_L$: Overturning moment due to longitudinal loads ($\text{kN}\cdot\text{m}$)
- $C_{max}$: Ultimate design leg compression ($\text{kN}$)
- $T_{max}$: Ultimate design leg uplift tension ($\text{kN}$)

---

## 7. Design Methodology & Tower Selection Procedure
1. **Alignment & Route Spotting:** Identify line deviation angles from survey alignment sheets.
2. **Select Tower Classification:**
   - $\theta \le 2^{\circ} \implies$ Type A (Suspension).
   - $2^{\circ} < \theta \le 15^{\circ} \implies$ Type B (Tension).
   - $15^{\circ} < \theta \le 30^{\circ} \implies$ Type C (Tension).
   - $30^{\circ} < \theta \le 60^{\circ} \implies$ Type D (Heavy Tension / Dead-End).
3. **Determine Body & Leg Extensions:** Check ground profile. For steep cross-slopes, select unequal leg extensions ($+1.5\text{ m}, +3.0\text{ m}, +6.0\text{ m}$) to avoid massive benching excavation.
4. **Compute Factored Tower Loading:** Apply IS 802 load combinations (Normal Reliability Case, Security / Broken-Wire Case, Safety Case).
5. **Compute Base Reactions:** Determine $C_{max}, T_{max}$, and base shear $V_T, V_L$ to size foundations.

---

## 8. Fully Solved Numerical Example

### Problem Statement
A $400\text{ kV}$ Double-Circuit Type B Angle Tower has a line deviation angle $\theta = 12^{\circ}$.  
The tower carries 6 phase conductors (twin Moose bundles) and 2 OPGW groundwires.  
Given data:
- Horizontal tension per phase bundle under design wind condition: $T_h = 75.0\text{ kN}$
- Horizontal tension per OPGW wire: $T_{gw} = 28.0\text{ kN}$
- Wind span $S_w = 380\text{ m}$; Conductor unit wind load $F_{wc} = 69.89\text{ N/m}$
- Conductor attachment heights (above base): Bottom = $28\text{ m}$, Middle = $36\text{ m}$, Top = $44\text{ m}$, Peak = $52\text{ m}$
- Tower base width: $B = 8.5\text{ m}$
- Total factored dead weight of tower, conductors, and hardware: $P_V = 420\text{ kN}$

**Calculate:**
1. Transverse force at each cross-arm due to line deviation.
2. Total transverse overturning moment ($M_T$) at the tower base.
3. Maximum leg compression ($C_{max}$) and maximum leg uplift ($T_{max}$).

### Step-by-Step Solution

#### Step 1: Transverse Force due to Line Deviation Angle
Deviation angle $\theta = 12^{\circ} \implies \theta/2 = 6^{\circ}$.
$$\sin(6^{\circ}) = 0.10453$$
- Deviation force per phase cross-arm ($F_{dev,cond}$):
  $$F_{dev,cond} = 2 \cdot T_h \cdot \sin(6^{\circ}) = 2 \cdot 75.0\text{ kN} \cdot 0.10453 = 15.68\text{ kN}$$
- Deviation force per groundwire peak ($F_{dev,gw}$):
  $$F_{dev,gw} = 2 \cdot T_{gw} \cdot \sin(6^{\circ}) = 2 \cdot 28.0\text{ kN} \cdot 0.10453 = 5.85\text{ kN}$$

#### Step 2: Transverse Wind Force on Conductors
Wind span $S_w = 380\text{ m}$.
- Wind load per phase:
  $$F_{wind,cond} = 69.89\text{ N/m} \cdot 380\text{ m} = 26558\text{ N} = 26.56\text{ kN}$$
- Wind load on groundwire (diameter $12.5\text{ mm}$, $P_d = 1100\text{ N/m}^2$, $C_d = 1.0$):
  $$F_{wind,gw} = 1100 \cdot 0.0125 \cdot 1.0 \cdot 380 = 5225\text{ N} = 5.23\text{ kN}$$

#### Step 3: Total Transverse Force per Attachment Level
Each phase cross-arm carries 1 phase bundle per side (2 circuits $\implies$ 2 phases per height level).
- Total horizontal force per cross-arm level ($F_T = 2 \times (F_{dev,cond} + F_{wind,cond})$):
  $$F_{T,level} = 2 \cdot (15.68 + 26.56) = 2 \cdot 42.24 = 84.48\text{ kN}$$
- Total horizontal force at Groundwire Peak ($F_{T,peak} = 2 \times (F_{dev,gw} + F_{wind,gw})$):
  $$F_{T,peak} = 2 \cdot (5.85 + 5.23) = 2 \cdot 11.08 = 22.16\text{ kN}$$

#### Step 4: Overturning Moment at Tower Base ($M_T$)
$$M_T = (F_{T,bottom} \cdot 28) + (F_{T,middle} \cdot 36) + (F_{T,top} \cdot 44) + (F_{T,peak} \cdot 52)$$
$$M_T = (84.48 \cdot 28) + (84.48 \cdot 36) + (84.48 \cdot 44) + (22.16 \cdot 52)$$
$$M_T = 84.48 \cdot (28 + 36 + 44) + (22.16 \cdot 52)$$
$$M_T = 84.48 \cdot 108 + 1152.32 = 9123.84 + 1152.32 = 10276.16\text{ kN}\cdot\text{m}$$
*(Adding factored wind on tower lattice structure body $\approx 1800\text{ kN}\cdot\text{m}$ gives total $M_T \approx 12076\text{ kN}\cdot\text{m}$).*

#### Step 5: Leg Reactions
Total vertical load $P_V = 420\text{ kN}$, Base width $B = 8.5\text{ m}$.
$$R_{leg} = \frac{P_V}{4} \pm \frac{M_T}{2 B}$$
$$\frac{P_V}{4} = \frac{420}{4} = 105.0\text{ kN}$$
$$\frac{M_T}{2 B} = \frac{12076}{2 \cdot 8.5} = \frac{12076}{17.0} = 710.35\text{ kN}$$
- **Maximum Leg Compression ($C_{max}$):**
  $$C_{max} = 105.0 + 710.35 = 815.35\text{ kN}$$
- **Maximum Leg Uplift ($T_{max}$):**
  $$T_{max} = 105.0 - 710.35 = -605.35\text{ kN (Tension / Uplift)}$$

#### Step 6: Reasonableness Check
The uplift force ($605.35\text{ kN} \approx 61.7\text{ tonnes}$) heavily dominates the gravity dead weight ($105\text{ kN}$). This proves why transmission tower footings are fundamentally governed by uplift stability rather than downward soil bearing pressure.

---

## 9. Engineering Application
In hilly or undulating terrain, forcing a standard symmetric tower base results in deep, expensive hillside benching and slope destabilization. Modern transmission line engineering uses **unequal leg extensions** (e.g., downhill legs extended by $+3.0\text{ m}$ or $+6.0\text{ m}$ relative to uphill legs). The structural model in PLS-TOWER must accurately reflect the staggered boundary coordinates to capture torsional eccentricity.

---

## 10. Code and Standard References
- **IS 802 (Part 1 / Sec 1): 1995:** Clause 8 (Classification of towers), Clause 10 (Computation of loads).
- **CBIP Manual No. 268:** Transmission Line Manual, Chapter 4 (Tower Types and Layout).
- **ASCE Manual 52 / 10:** Guide for Design of Steel Transmission Towers.

---

## 11. Common Errors and Misconceptions
- **Error:** Using suspension towers (Type A) for small angles up to $5^{\circ}$ to save cost.
  *Correction:* Suspension insulator strings swing transversely under line deviation tension. Even a $3^{\circ}$ angle can cause the insulator string to violate minimum electrical clearance to the cross-arm body under wind, causing line flashovers. Strain towers (Type B) must be used.
- **Error:** Assuming leg compression equals leg uplift in magnitude.
  *Correction:* Tower gravity self-weight acts downward, increasing compression ($+P_V/4$) and decreasing net uplift ($-P_V/4$).

---

## 12. Interview Questions & Postgraduate Answers

### Q1: Why are the cross-arms of high-voltage transmission towers staggered or offset horizontally in double-circuit towers?
**Answer:** In double-circuit vertical configuration towers, middle cross-arms are extended horizontally by $0.5\text{ m} - 1.0\text{ m}$ farther than top and bottom cross-arms. This horizontal offset prevents flashover during **sleet jump / ice shedding** or high-temperature wind galloping. When accumulated ice suddenly drops off a lower phase conductor, the conductor rebounds upward dynamically. If the phases were aligned vertically in the same plane, the jumping conductor would breach electrical clearance with the middle phase, resulting in a devastating phase-to-phase short-circuit fault.

### Q2: What dictates the base width to height ratio of a self-supporting lattice transmission tower?
**Answer:** The base width to height ratio ($B/H$) typically ranges between $1/4$ and $1/5$ (around $0.20 - 0.25$). This ratio represents an economic optimization between structural steel superstructure weight and foundation cost:
- A narrower base ($B/H < 0.15$) increases leg forces dramatically ($R \propto 1/B$), requiring very heavy steel leg angle profiles and massive foundation concrete to resist enormous uplift.
- A wider base ($B/H > 0.30$) reduces leg forces, but significantly increases the lengths and tonnage of web bracings, diaphragm members, and Right-of-Way (RoW) acquisition costs.

---

## 13. Advanced Questions & Follow-Up Reasoning
**Scenario:** A 400 kV Type D tension tower undergoes a broken-wire event on the top left cross-arm.
- *Interviewer Follow-up:* Which bracing members experience the highest stress surge, and why?
- *Engineering Defense:* The broken wire releases up to $75\text{ kN}$ of longitudinal tension at a moment arm of $d_{arm} \approx 6.5\text{ m}$ from the tower centerline. This applies a massive torsional shock moment $M_z \approx 487.5\text{ kN}\cdot\text{m}$ combined with a longitudinal overturning moment $M_L$. The horizontal plan diaphragms and waist diagonal bracings carry this torque via pure shear. If the plan diaphragm lacks adequate stiffness, the square cross-section will rhomboidally distort (shear rack), shedding enormous secondary out-of-plane bending moments into the tower leg angles, triggering catastrophic leg buckling.

---

## 14. Revision Summary
- Type A ($0-2^{\circ}$), Type B ($2-15^{\circ}$), Type C ($15-30^{\circ}$), Type D ($30-60^{\circ}$ & terminal).
- Transverse tension force scales with $2 T_h \sin(\theta/2)$.
- Tower leg loads are dominated by the overturning moment couples ($M_T / 2B$).
- Net leg uplift ($T_{max} = -P_V/4 + M_T/2B$) governs tower foundation design.
