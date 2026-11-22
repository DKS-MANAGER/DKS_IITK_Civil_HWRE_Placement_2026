# Tower Foundation Design Checks: Uplift, Bearing & Stability

> **Scope:** Design principles and stability checks (Frustum of Earth Uplift, Bearing Pressure, Overturning, Sliding, and Chimney Reinforcement) per IS 4091: 1979 `[STANDARD]`.

---

## 1. The Four Mandatory Foundation Stability Checks

Every transmission tower footing must satisfy four independent structural stability checks under ultimate design load combinations:

```
┌────────────────────────────────────────────────────────────────────────┐
│                   FOUR MANDATORY FOUNDATION CHECKS                     │
├────────────────────┬───────────────────────────────────────────────────┤
│ 1. Uplift Capacity │ Resistance against vertical pull-out              │
│    Check           │ Ruptures soil pyramid: Uplift Cap >= Ult Uplift   │
├────────────────────┼───────────────────────────────────────────────────┤
│ 2. Bearing Capacity│ Base pressure <= Safe/Ultimate Bearing Capacity   │
│    Check           │ q_max = (P/A) + (M/Z) <= q_allowable              │
├────────────────────┼───────────────────────────────────────────────────┤
│ 3. Overturning     │ Factor of safety against foundation tilting       │
│    Stability       │ Resisting Moment / Overturning Moment >= 1.5      │
├────────────────────┼───────────────────────────────────────────────────┤
│ 4. Sliding         │ Horizontal base shear resisted by friction/adhesion│
│    Resistance      │ Friction Force (μ P) >= Lateral Shear H           │
└────────────────────┴───────────────────────────────────────────────────┘
```

---

## 2. Uplift Design: The Inverted Frustum of Earth Method (IS 4091)

Under maximum wind or broken-wire conditions, the windward tower legs experience severe vertical uplift ($P_{uplift}$). 

### Mathematical Formulation
IS 4091 establishes that the uplift resistance is provided by the self-weight of the foundation plus the weight of an inverted truncated pyramid (frustum) of soil spreading outward from the base pad at an angle $\theta$:

```
                      Natural Ground Level
            ─────────────────┬─────────────────
             \               │               /
              \              │              /
               \      SOIL   │    SOIL     /  Frustum angle θ
                \   FRUSTUM  │   FRUSTUM  /   (typically 20° to 30°)
                 \           │           /
                  \        ┌─┴─┐        /
                   \       │   │ Chimney
                    \    ┌─┴───┴─┐    /
                     └───┤  PAD  ├───┘
                         └───────┘ Base width B
```

- **Frustum Spread Angle ($\theta$):**
  - Dry cohesive/granular soil: $\theta = 20^\circ$ to $30^\circ$ (depends on $\phi$).
  - Submerged soil (below GWT): $\theta$ is halved ($\theta = 10^\circ$ to $15^\circ$) due to loss of apparent cohesion.

### Uplift Capacity Equation
$$U_{capacity} = W_{concrete} + W_{soil}$$
For a square pad of base width $B$ at depth $D$ with soil spreading at angle $\theta$:
- Base dimensions of frustum at bottom: $B \times B$.
- Top dimensions of frustum at surface: $B_{top} = B + 2 D \tan\theta$.
- Volume of inverted soil frustum (excluding concrete chimney):
  $$V_{total} = \frac{D}{3} \left[B^2 + B_{top}^2 + B \cdot B_{top}\right]$$
  $$V_{soil} = V_{total} - V_{concrete\_chimney}$$
- Weight of Resisting Soil:
  $$W_{soil} = V_{soil} \cdot \gamma_{soil}$$
  where $\gamma_{soil} = \gamma'$ (submerged unit weight $\approx 8\text{ kN/m}^3$) if water table is at ground level!

### Factor of Safety Against Uplift
$$\frac{U_{capacity}}{P_{uplift}} \ge FS_{uplift}$$
- Under IS 4091: $FS_{uplift} \ge 1.50$ for Normal Reliability Condition; $FS_{uplift} \ge 1.20$ for Broken-Wire Condition.

---

## 3. Base Bearing Pressure Check

The base pad must distribute maximum downward leg compression and lateral shear moments safely into the soil:
$$q_{base} = \frac{P_{compression} + W_{footing}}{B^2} \pm \frac{M_x}{Z_x} \pm \frac{M_y}{Z_y}$$
where $M_x = H_y \cdot D$ and $M_y = H_x \cdot D$ are overturning moments caused by horizontal shears acting at foundation depth $D$.
- **Criteria:**
  1. $q_{max} \le q_{ultimate} / FS_{bearing}$ (where $FS_{bearing} \ge 2.5$).
  2. $q_{min} \ge 0$ (Zero base tension / uplift across pad footprint under compression case).

---

## 4. Chimney Structural Design & Stub Setting

The concrete chimney behaves as a cantilever beam subjected to high lateral shear $H$ and axial tension/compression:
- **Chimney Reinforcement:** Vertical rebars resisting bending moment $M = H \cdot D_{chimney}$.
- **Stub Angle Anchorage:** The tower steel stub angle extends deep into the chimney. High-strength **stub cleats** (shear plates welded/bolted to the stub) transfer tensile pull-out forces directly into the surrounding concrete through mechanical bearing.
