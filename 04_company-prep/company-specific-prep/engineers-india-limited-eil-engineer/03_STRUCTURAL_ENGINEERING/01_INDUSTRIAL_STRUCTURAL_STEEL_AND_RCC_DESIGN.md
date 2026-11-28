# Industrial Structural Engineering: Steel & RCC Design

> **Module 03: Structural Engineering**  
> **Target Role:** Engineer (Civil / Structural / Industrial Infrastructure)  
> **Key Standards:** IS 800:2007, IS 456:2000, IS 875 (Parts 1-5), IS 1893 (Parts 1 & 4), IS 13920  
> **Focus:** Pipe racks, process structures, connections, load combinations, and structural stability

---

## 1. Governing Codes, Materials & Structural Philosophy

In industrial petrochemical plants, structures support piping, heavy pressure vessels, heat exchangers, and electrical cable trays under severe thermal and operational conditions.

### A. Material Specifications:
1. **Structural Steel (IS 2062):**
   - Grade E250 (Fe 410 W): Yield strength $f_y = 250\text{ MPa}$, Ultimate tensile strength $f_u = 410\text{ MPa}$. Used for secondary platforms, ladders, handrails, purlins, and girts.
   - Grade E350 (Fe 490): Yield strength $f_y = 350\text{ MPa}$, Ultimate tensile strength $f_u = 490\text{ MPa}$. Used for primary pipe rack columns, heavy transverse beams, crane girders, and heavily loaded equipment support tiers.
   - Fasteners: High Strength Friction Grip (HSFG) bolts conforming to IS 4000 / IS 3757 (Grade 8.8 and 10.9) for all primary moment-resisting and cyclic joints; black bolts (Grade 4.6) restricted to purlins, girts, and secondary bracings.
2. **Reinforced Concrete (IS 456:2000):**
   - Concrete grade: Minimum M30 for foundations, pedestals, and grade beams; M35 or M40 for structures in aggressive marine/chemical exposure.
   - Reinforcing steel: High-yield strength deformed bars conforming to IS 1786 (Grade Fe 500D or Fe 550D) with minimum elongation $\ge 14.5\%$ for seismic ductility.

---

## 2. Pipe Rack Structural Design (IS 800:2007)

Pipe racks are multi-tier structural steel portal frameworks running through the center of process plants to support utility and process piping, air coolers (fin fans), and electrical/instrumentation cable trays.

```
       Tier 4: Air Cooled Heat Exchangers (Fin Fans)
       ═════════════════════════════════════════════
       Tier 3: Electrical & Instrumentation Cable Trays
       ─────────────────────────────────────────────
       Tier 2: Utility Piping (Steam, Nitrogen, Cooling Water, Air)
       ─────────────────────────────────────────────
       Tier 1: Process Piping (Crude, Hydrocarbons, Slurry)
       ═════════════════════════════════════════════
          ║                                     ║
          ║ Column B2                           ║ Column B1
          ║                                     ║
       ───┴─── Pedestal                      ───┴─── Pedestal
```

### A. Loading Matrix on Pipe Racks:
1. **Dead Load ($DL$):**
   - Self-weight of steel framing, walkways, grating (typically $0.75\text{ kN/m}^2$), and piping.
   - Piping dead weight: Estimated on a distributed area load basis during preliminary design:
     - Moderately dense piping tier: $1.5 - 2.5\text{ kN/m}^2$.
     - Densely packed process tier: $3.0 - 5.0\text{ kN/m}^2$.
     - Plus concentrated loads from isolated heavy valves and lines ($\ge 16\text{ inch}$ diameter).
2. **Live Load ($LL$):**
   - Maintenance load on walkways and platforms: $2.5 - 3.0\text{ kN/m}^2$ (IS 875 Part 2).
3. **Piping Operating & Test Content Load:**
   - Hydrotest load: Weight of piping filled with water ($1000\text{ kg/m}^3$) during pre-commissioning testing. Usually assumed that only one or two large lines are tested simultaneously.
4. **Thermal Expansion / Friction Loads ($F_T$):**
   - As high-temperature steam or process lines expand along the rack, friction forces develop at the pipe support shoes resting on transverse steel beams.
   - Transverse friction force: $F_T = \mu \sum W_{pipe}$, where $\mu = 0.3$ for steel-on-steel contact; $\mu = 0.1$ for Teflon / PTFE slide plates.
   - Anchor loads: Where pipes are rigidly anchored to transverse beams to direct thermal expansion toward expansion loops, massive horizontal forces (10 to 100 kN per line) act longitudinally on the rack.
5. **Wind Load ($WL$ - IS 875 Part 3):**
   - Design wind speed $V_z = V_b \cdot k_1 \cdot k_2 \cdot k_3 \cdot k_4$.
   - Effective projected area: Pipe racks do not present solid walls. Wind force is calculated using the projected diameter of outer pipes plus insulation, augmented by a shielding factor for interior pipes, and 1.2 to 1.5 multiplier for pipe fittings and trays.
6. **Seismic Load ($EL$ - IS 1893 Part 4):**
   - Design base shear $V_B = A_h W$, where $A_h = \frac{Z}{2} \frac{I}{R} \frac{S_a}{g}$.
   - Importance factor $I = 1.5$ for hydrocarbon and petrochemical facilities.
   - Response reduction factor $R = 4.0$ to $5.0$ for Special Moment Resisting Frames (SMRF) with ductile detailing.

### B. Structural Framing Schemes:
- **Transverse Direction (Cross-plant):** Moment-resisting rigid frames (portals) with rigid moment connections between columns and transverse beams to permit unhindered passage of pipes along the rack.
- **Longitudinal Direction (Along-plant):** Concentric braced frames (X-bracing, inverted-V / chevron bracing) placed in designated bays (typically every 4 to 6 bays, or 30-40 m intervals) to resist longitudinal wind, seismic, thermal friction, and pipe anchor thrusts without obstructing transverse pipe exits.

---

## 3. Critical Load Combinations (IS 800:2007 Table 4)

In Limit State Design (LSD), the design actions are checked against ultimate strength and serviceability criteria:

| Load Case | Combination Description | Ultimate Limit State (ULS) Factor | Serviceability Limit State (SLS) Factor |
|---|---|---|---|
| **LC 1: Gravity Operating** | $DL + LL + Operating\ Piping + Thermal$ | $1.5 DL + 1.5 LL + 1.5 OP + 1.2 F_T$ | $1.0 DL + 1.0 LL + 1.0 OP + 1.0 F_T$ |
| **LC 2: Wind Governing** | $DL + Operating\ Piping + Wind + Thermal$ | $1.2 DL + 1.2 OP + 1.2 WL + 1.0 F_T$ | $1.0 DL + 1.0 OP + 1.0 WL + 0.8 F_T$ |
| **LC 3: Seismic Governing** | $DL + Operating\ Piping + Seismic$ | $1.2 DL + 1.2 OP + 1.2 EL$ | $1.0 DL + 1.0 OP + 1.0 EL$ |
| **LC 4: Hydrotest + Wind** | $DL + Hydrotest\ Load + Reduced\ Wind$ | $1.5 DL + 1.5 HT + 0.75 WL$ | $1.0 DL + 1.0 HT + 0.5 WL$ |
| **LC 5: Minimum Gravity Overturning**| $0.9 DL + 1.5 WL \text{ or } 1.5 EL$ | $0.9 DL + 1.5 WL / EL$ | $1.0 DL + 1.0 WL / EL$ |

---

## 4. Design-Oriented Numerical: Pipe Rack Transverse Portal Frame

### Problem Statement:
A single-tier industrial pipe rack frame of span $L = 6.0\text{ m}$ and height $H = 5.0\text{ m}$ is subjected to:
- Total factored distributed vertical gravity load (including steel, pipes filled with liquid, and live load) $w_u = 35\text{ kN/m}$.
- Factored horizontal thermal anchor force at beam level $H_{u,thermal} = 40\text{ kN}$.
- Factored horizontal wind shear at beam level $H_{u,wind} = 25\text{ kN}$.
The columns are rigidly fixed at their base to concrete pedestals. Steel grade is E250 ($f_y = 250\text{ MPa}$).

### A. Given Data & Governing Assumptions:
- Frame geometry: Symmetrical portal frame, span $L = 6.0\text{ m}$, column height $h = 5.0\text{ m}$.
- Total lateral force $P_u = H_{u,thermal} + H_{u,wind} = 40 + 25 = 65\text{ kN}$.
- Modulus of Elasticity $E = 2 \times 10^5\text{ MPa}$.
- Columns and beam are rigidly connected (moment frame). Assume relative stiffness ratio $k = \frac{I_b / L}{I_c / h} = 1.0$.

### B. Governing Equations (Portal Analysis by Slope-Deflection):
For a portal frame with fixed bases subjected to lateral load $P_u$:
$$\text{Base shear per column: } V_{base} = \frac{P_u}{2} = \frac{65}{2} = 32.5\text{ kN}$$
Lateral column moment at base and top (approximate portal method):
$$M_{c,top} = V_{base} \cdot \frac{h}{2} = 32.5 \times 2.5 = 81.25\text{ kNm}$$
$$M_{c,base} = V_{base} \cdot \frac{h}{2} = 81.25\text{ kNm}$$

For gravity load $w_u = 35\text{ kN/m}$ on fixed-ended beam:
$$M_{g,fixed} = \frac{w_u L^2}{12} = \frac{35 \times 6^2}{12} = 105.0\text{ kNm}$$
Distribution to columns with stiffness ratio $k = 1.0$:
$$M_{g,corner} \approx \frac{w_u L^2}{12} \cdot \frac{k}{k + 2} = 105 \times \frac{1}{3} = 35.0\text{ kNm}$$

### C. Combined Bending Moments:
- Maximum corner moment (Beam-to-Column joint):
  $$M_{u,max} = M_{c,top} + M_{g,corner} = 81.25 + 35.0 = 116.25\text{ kNm}$$
- Axial load in windward / leeward columns:
  $$N_{u,gravity} = \frac{w_u L}{2} = \frac{35 \times 6}{2} = 105.0\text{ kN}$$
  $$N_{u,overturning} = \frac{P_u \cdot h}{L} = \frac{65 \times 5}{6} = 54.17\text{ kN}$$
  - Leeward column total axial compression: $N_{u,comp} = 105.0 + 54.17 = 159.17\text{ kN}$.
  - Windward column total axial load: $N_{u,tens} = 105.0 - 54.17 = 50.83\text{ kN}$ (Net compression, no uplift).

### D. Section Selection & Capacity Verification (IS 800:2007 Cl. 9.3):
Try **ISMB 350** for Column:
- Depth $h = 350\text{ mm}$, Flange width $b_f = 140\text{ mm}$, $t_f = 14.2\text{ mm}$, $t_w = 8.1\text{ mm}$.
- Sectional area $A = 66.71\text{ cm}^2 = 6671\text{ mm}^2$.
- Section modulus $Z_{pz} = 889.6\text{ cm}^3 = 889.6 \times 10^3\text{ mm}^3$.
- Plastic moment capacity:
  $$M_{dz} = \frac{\beta_b Z_{pz} f_y}{\gamma_{m0}} = \frac{1.0 \times 889.6 \times 10^3 \times 250}{1.10} \times 10^{-6} = 202.18\text{ kNm}$$
- Design compressive strength $P_d = A f_{cd}$:
  - Effective length $KL = 1.2 \times 5000 = 6000\text{ mm}$ (partially restrained sway frame).
  - Radius of gyration $r_z = 14.29\text{ cm} = 142.9\text{ mm}$.
  - Slenderness $\lambda = \frac{KL}{r_z} = \frac{6000}{142.9} = 41.98$.
  - For buckling curve 'a' (rolled I-section about major axis), $f_{cd} \approx 206\text{ MPa}$.
  - $P_d = 6671 \times 206 \times 10^{-3} = 1374.2\text{ kN}$.
- Combined Axial + Bending Interaction Check (IS 800 Cl. 9.3.1.1):
  $$\frac{N_u}{P_d} + \frac{M_{uz}}{M_{dz}} = \frac{159.17}{1374.2} + \frac{116.25}{202.18} = 0.116 + 0.575 = 0.691 \le 1.0 \quad \text{[SAFE, 30.9% MARGIN]}$$
