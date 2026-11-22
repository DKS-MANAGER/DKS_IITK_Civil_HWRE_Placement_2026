# RCC Design of Tower Foundations per IS 456:2000

> **Scope:** Limit State Design of reinforced concrete pad footings and chimneys (Flexure, One-Way Shear, Two-Way Punching Shear, Crack Width, Durability) `[STANDARD]` `[IS-456]`.

---

## 1. Structural Action of Tower Footing Components

A transmission tower foundation comprises two primary reinforced concrete elements:
1. **Vertical Chimney (Pedestal):** Acts as a stub-column/cantilever subjected to axial compression/tension combined with biaxial lateral shear.
2. **Base Pad (Footing Slab):** Acts as an inverted cantilever subjected to upward soil pressure when loaded in compression, or downward soil/concrete self-weight when resisting uplift.

```
                         CHIMNEY & PAD REBAR SCHEMATIC
                                      │
                         ┌────────────┼────────────┐
                         ▼            ▼            ▼
                    Chimney Ties   Vertical    Pad Bottom &
                    (Lateral Ties) Main Bars   Top Mesh (Flexure)
```

---

## 2. Limit State Design Checks (IS 456:2000)

### Flexural Design of Base Pad
The critical section for bending moment is taken at the face of the chimney:
$$M_u = \frac{q_u \cdot (B - b_c)^2}{8} \cdot B$$
Required flexural steel:
$$A_{st} = \frac{0.5 f_{ck}}{f_y} \left[1 - \sqrt{1 - \frac{4.59 M_u}{f_{ck} b d^2}}\right] b d$$
- **Dual Rebar Mesh Requirement:** Because the pad resists both upward soil pressure (compression case) and downward concrete/soil weight (uplift case), **both bottom and top reinforcement meshes** are mandatory in transmission tower footings!

### One-Way Shear Check
- Critical section located at distance $d$ (effective depth) from the face of the chimney.
- Factored nominal shear stress $\tau_v = \frac{V_u}{b d}$.
- Must satisfy: $\tau_v \le \tau_c$ (per IS 456 Table 19 for given $100 A_{st} / b d$). Shear reinforcement should be avoided in footings by providing sufficient slab depth $D$.

### Two-Way (Punching) Shear Check
- Critical perimeter located at distance $d/2$ all around the chimney perimeter ($b_o = 4 (b_c + d)$).
- Factored punching shear stress:
  $$\tau_{vp} = \frac{V_{up}}{b_o \cdot d} \le k_s \cdot \tau_c$$
  where $\tau_c = 0.25 \sqrt{f_{ck}}$ and $k_s = (0.5 + \beta_c) \le 1.0$.

---

## 3. Durability & Concrete Cover (IS 456 Clauses 8 & 26.4)

In aggressive saline/marine coastal environments (Jamnagar, Gujarat):
- **Exposure Condition:** Severe to Very Severe.
- **Minimum Concrete Grade:** M30 or M35.
- **Minimum Cementitious Content:** $340\text{ kg/m}^3$ with maximum water-cement ratio $w/c \le 0.45$.
- **Clear Concrete Cover:**
  - Base Pad bottom and sides cast against PCC mud mat: **$50\text{ mm}$**.
  - Chimney faces exposed to soil: **$75\text{ mm}$**.
