# Tower Types, Configurations & Structural Spotting

> **Scope:** Engineering classification of overhead transmission towers (Suspension, Tension, Dead-end, Special River Crossings), self-supporting vs guyed geometry, body extensions, and line spotting principles `[STANDARD]` `[IS-802-P1]`.

---

## 1. Functional Tower Classifications (IS 802 / IS 5613)

Overhead lines utilize distinct tower types based on the line deviation angle and functional position along the route:

```
┌────────────────────────────────────────────────────────────────────────┐
│                        TOWER CLASSIFICATIONS                           │
├──────┬─────────────────┬─────────────────┬─────────────────────────────┤
│ Type │ Common Name     │ Deviation Angle │ Primary Functional Role     │
├──────┼─────────────────┼─────────────────┼─────────────────────────────┤
│ A    │ Suspension (DA) │ 0° to 2°        │ Tangent straight-line runs. │
│ B    │ Light Tension   │ 2° to 15°       │ Small line deviation angle. │
│ C    │ Medium Tension  │ 15° to 30°      │ Moderate route deviation.   │
│ D    │ Heavy Tension / │ 30° to 60°      │ Severe angle, dead-end,     │
│      │ Dead-End (DD)   │ or Terminal     │ or substation termination.  │
│ Sp   │ Special River / │ Tailored        │ Navigable river crossings   │
│      │ Highway Portal  │                 │ with spans > 800 - 1,200 m. │
└──────┴─────────────────┴─────────────────┴─────────────────────────────┘
```

### Type A (Suspension Tower — Tangent)
- **Mechanical Action:** Conductors are suspended from vertical I-strings or V-strings. The tower carries vertical conductor dead weight and transverse wind load. Conductor longitudinal tensions in adjacent spans balance each other under normal conditions.
- **Broken-Wire Condition:** Must be designed for unbalanced longitudinal tension occurring when one conductor broken wire slips or snaps, causing cross-arm deflection and torsion.
- **Prevalence:** Comprises $70\% - 80\%$ of total towers on a typical long-distance transmission line.

### Type B / Type C (Angle / Tension Towers)
- **Mechanical Action:** Conductors are dead-ended or attached to strain insulator strings in horizontal tension. The tower resists the large resultant horizontal vector of conductor tension created by the route deviation angle $\theta$:
  $$F_T = 2 T \sin\left(\frac{\theta}{2}\right)$$
- **Structural Body:** Significantly wider base and heavier angle leg sections than Type A towers.

### Type D (Dead-End / Terminal Tower)
- **Mechanical Action:** Placed at substation entry terminals or every $3 - 5\text{ km}$ along long runs as an anchor structure to isolate cascading line failures. Must withstand 100% full conductor tension on one side with zero tension on the slack span side into the substation gantries.

---

## 2. Geometric Configuration & Tower Types

```
       SELF-SUPPORTING                 SELF-SUPPORTING                  GUYED-V
        DOUBLE CIRCUIT                  SINGLE CIRCUIT                  TOWER
           (VERTICAL)                    (HORIZONTAL)
              ▲                               ▲                          ▲   ▲
            ┌─┴─┐                           ┌─┴─┐                        │   │
           ─┤   ├─                        ──┴───┴──                    ──┴───┴──
           ─┤   ├─                         (Waist)                        \ /
           ─┤   ├─                         ╱     ╲                         V (Mast)
            │   │                         ╱       ╲                       / \ (Guys)
           ╱     ╲                       ╱         ╲                     /   \
          ╱       ╲                     ╱           ╲                   ●     ●
```

1. **Self-Supporting Double-Circuit (Vertical Configuration):**
   - Conductors arranged vertically with three cross-arms on each side.
   - Narrow Right-of-Way (RoW) footprint; highly suitable for densely populated or expensive corridors in Western India (Gujarat/Maharashtra).
   - Tall tower body ($45 - 65\text{ m}$ for 400 kV; up to $85\text{ m}$ for 765 kV).
2. **Self-Supporting Single-Circuit (Horizontal / Waist / Delta Configuration):**
   - Conductors arranged horizontally or in a delta triangular pattern.
   - Lower total height, reducing wind drag and visual profile; requires wider RoW corridor.
3. **Guyed Towers (Guyed-V / Guyed-Y):**
   - Central latticed steel mast supported by four high-tensile steel guy cables anchored into concrete deadmen.
   - Extremely light steel weight ($40\% - 50\%$ lighter than self-supporting towers), but occupies massive ground footprint. Rarely used in agricultural India due to right-of-way disputes.

---

## 3. Tower Body Extensions & Leg Extensions

Because transmission corridors traverse undulating terrain, dunes, canals, and river banks, towers utilize modular extensions:
- **Body Extensions ($+3\text{ m}, +6\text{ m}, +9\text{ m}, +12\text{ m}$):** Inserted below the standard tower body to elevate cross-arms and ensure CEA ground clearance over major obstacles (highways, railway tracks, navigable rivers, existing power line crossings).
- **Unequal Leg Extensions (Hillside Extensions):** When a tower is spotted on side-sloping ground, individual legs are extended independently (e.g., Leg A standard, Leg B $+1.5\text{ m}$, Leg C $+3\text{ m}$, Leg D $+4.5\text{ m}$) to avoid extensive benching/excavation and soil erosion.

---

## 4. Tower Spotting & Longitudinal Profile Optimization

**Tower Spotting** is the engineering process of locating towers along the surveyed longitudinal ground profile (typically performed in **PLS-CADD**) `[STANDARD]`:

```
Ground Profile Elevation (m)
  ▲
70│            [Tower 12]                      [Tower 13]
  │               ▲                               ▲
60│               │                               │
50│        ───────┼───────────────────────────────┼────────  Catenary Curve
  │               │      Minimum CEA Clearance    │
40│               │            ▲                  │
30│    Ground ────┼────────────┼──────────────────┼────────  Ground Terrain
  └───────────────┴────────────┴──────────────────┴────────► Chainage (m)
```

### Spotting Optimization Constraints:
1. **Clearance Envelope:** The lowest sag point of the conductor catenary at maximum operating temperature must strictly exceed CEA statutory clearance ($8.84\text{ m}$ for 400 kV; $15.5\text{ m}$ for 765 kV) above any ground point.
2. **Weight Span Ratio:** The ratio of vertical weight span to horizontal wind span ($L_v / L_w$) must stay within safe limits ($0.6 \le L_v / L_w \le 1.5$) under cold wind conditions to prevent insulator swing exceeding electrical clearance.
3. **Uplift Elimination:** Prevent negative weight span ($L_v < 0$) on suspension towers during cold winter nights.
