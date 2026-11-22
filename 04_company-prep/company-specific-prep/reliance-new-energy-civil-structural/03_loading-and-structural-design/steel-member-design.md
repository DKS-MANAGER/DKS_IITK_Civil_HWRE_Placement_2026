# Steel Angle Member Design & Buckling per IS 802

> **Scope:** Design of hot-rolled equal angle sections (ISA) in compression and tension, slenderness ratio limits ($\lambda$), and bolted connection design per IS 802 (Part 1/Sec 2): 1992 `[STANDARD]`.

---

## 1. Slenderness Ratio Limits ($\lambda = L_{eff} / r_{min}$)

Under IS 802 (Part 1/Sec 2), structural members must satisfy maximum slenderness limits to prevent excessive out-of-straightness, vibration, and premature buckling:

| Member Category in Tower | IS 802 Maximum Slenderness ($\lambda$) | Governing Radius of Gyration |
|---|---|---|
| **Corner Leg Members** | $\lambda \le 120$ | $r_x, r_y$ or $r_v$ depending on bracing plane. |
| **Primary Bracing (Diagonals)** carrying calculated stress | $\lambda \le 200$ | $r_v$ (minor principal axis of single angle). |
| **Cross-Arm Members** (carrying tension/compression) | $\lambda \le 150$ | $r_x$ or $r_v$. |
| **Redundant Members** (bracing legs to reduce unsupported length) | $\lambda \le 250$ | $r_v$. |

---

## 2. Permissible Compressive Stress ($F_{cd}$) in Angle Sections

Unlike standard building columns where symmetric I-sections are loaded concentrically, transmission tower members are **single angle sections connected by one leg** with inherent eccentricities.

### IS 802 (Part 1/Sec 2) Compressive Stress Equations
For structural steel grade E250 ($f_y = 250\text{ MPa}$) and E350 ($f_y = 350\text{ MPa}$):

1. **For Leg Members concentrically loaded (or connected on both legs):**
   - For $\frac{L}{r} \le C_c$:
     $$F_{cd} = \left[1 - 0.5 \left(\frac{L/r}{C_c}\right)^2\right] \cdot f_y$$
   - For $\frac{L}{r} > C_c$:
     $$F_{cd} = \frac{\pi^2 E}{(L/r)^2}$$
   where $C_c = \pi \sqrt{\frac{2 E}{f_y}} \approx 126$ for E250 steel.

2. **For Single Angle Diagonals connected by one leg (Eccentricity Penalty):**
   Due to bolt eccentricity through one flange:
   - For $\frac{L}{r} \le C_c$:
     $$F_{cd} = \left[1 - 0.5 \left(\frac{L/r}{C_c}\right)^2\right] \cdot (0.85 \cdot f_y)$$
   - For $\frac{L}{r} > C_c$:
     $$F_{cd} = \frac{\pi^2 E}{(L/r)^2} \times 0.70$$

---

## 3. Tension Member Capacity (IS 802)

For members carrying net axial tension $T$:
$$T_{capacity} = A_{net} \cdot f_y$$
where $A_{net}$ is the net effective cross-sectional area after deducting bolt holes:
- For equal angle connected by one leg:
  $$A_{net} = A_1 + A_2 \cdot k$$
  where $A_1$ is net area of connected leg ($A_1 = (b - t - d_h) t$), $A_2$ is gross area of outstanding leg ($A_2 = (b - t/2) t$), and $k = \frac{3 A_1}{3 A_1 + A_2}$.

---

## 4. Bolted Connection Design

Towers are assembled using **Grade 5.6** or **Grade 8.8** hot-dip galvanized structural bolts:
1. **Shear Capacity of Bolt ($P_s$):**
   $$P_s = \frac{\pi}{4} d_b^2 \cdot f_{vs}$$
   where allowable shear stress $f_{vs} \approx 255\text{ MPa}$ (for Gr 5.6) under IS 802.
2. **Bearing Capacity on Angle Flange ($P_{br}$):**
   $$P_{br} = d_b \cdot t \cdot f_{br}$$
   where allowable bearing stress $f_{br} \approx 510\text{ MPa}$ (for E250 steel), $d_b$ is bolt diameter ($16\text{ mm}, 20\text{ mm}, 24\text{ mm}$), and $t$ is thickness of thinner angle plate.
