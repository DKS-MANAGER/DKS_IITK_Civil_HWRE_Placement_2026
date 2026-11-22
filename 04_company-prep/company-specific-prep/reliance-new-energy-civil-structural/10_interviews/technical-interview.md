# Technical Interview Preparation Guide & Question Rehearsal

> **Scope:** In-depth technical questions, structural derivations, code provisions, and engineering defense for Manager / Team Member – Civil `[JD]`.

---

## 1. Transmission & Tower Engineering Questions

### Q1: "Explain how you determine whether a suspension tower or an angle tension tower is required at a specific route point."
**Structured Answer Framework:**
- **Engineering Principle:** Route alignment deviation angle ($\theta$) and longitudinal tension balance determine the structural duty of the tower.
- **Inputs & Criteria:**
  - If line deviation angle is between $0^\circ$ and $2^\circ$: Tangent **Type A (Suspension)** tower is selected. Conductors hang vertically from suspension strings; longitudinal tensions balance.
  - If line deviation angle is $2^\circ$ to $15^\circ$: **Type B (Light Tension)** tower is selected.
  - If deviation is $15^\circ$ to $30^\circ$: **Type C (Medium Tension)** tower is selected.
  - If deviation is $30^\circ$ to $60^\circ$ or at substation dead-ends: **Type D (Heavy Tension / Dead-End)** tower is mandatory.
  - Terrain checkpoints: If weight-to-wind span ratio ($L_v / L_w < 0.6$) indicates cold-weather conductor uplift on a crest or valley, a tension tower with strain insulator assemblies is spotted regardless of deviation angle to prevent uplift insulator failure.

---

### Q2: "How do you calculate the ruling span, and why can we not simply average the span lengths?"
**Structured Answer Framework:**
- **Derivation & Principle:** In a series of unequal spans between two dead-end anchor towers, conductors are clamped to suspension strings that swing freely along the line axis. Conductor tension equalizes dynamically across all spans. The **Ruling Span ($L_r$)** represents the equivalent uniform span whose tension variation with temperature and wind mirrors the behavior of the coupled span series:
  $$L_r = \sqrt{\frac{\sum L_i^3}{\sum L_i}}$$
- **Mathematical Rationale:** Conductor sag is proportional to $L^2$ ($S \propto L^2$) and excess curve length is proportional to $L^3$ ($\Delta \mathcal{L} \propto L^3 / T^2$). Simple arithmetic mean ($\sum L_i / N$) severely underestimates the elastic influence of longer spans, which dominate total tension variation.

---

## 2. Structural & Steel Design Questions

### Q3: "In PLS-TOWER or manual design, how do you verify member capacity for a single equal angle web diagonal connected by one leg?"
**Structured Answer Framework:**
- **Engineering Principle:** Single angles connected by one leg experience eccentric loading, inducing simultaneous axial compression, major/minor axis bending, and shear lag.
- **IS 802 (Part 1/Sec 2) Procedure:**
  1. Determine effective unbraced length $L_{eff}$ based on end joint fixity (bolted gusset).
  2. Compute slenderness ratio using the minor principal axis: $\lambda = L_{eff} / r_v$.
  3. Verify $\lambda \le 200$ (IS 802 limit for primary bracing).
  4. Compare $\lambda$ against column transition parameter $C_c = \pi \sqrt{2E/f_y} \approx 126$ (for E250).
  5. If $\lambda \le C_c$: Apply parabolic reduction formula with single-angle eccentricity factor ($0.85$):
     $$F_{cd} = \left[1 - 0.5 \left(\frac{\lambda}{C_c}\right)^2\right] \cdot (0.85 f_y)$$
  6. If $\lambda > C_c$: Apply Euler buckling with reduction factor $0.70$:
     $$F_{cd} = \frac{\pi^2 E}{\lambda^2} \times 0.70$$
  7. Compute allowable axial capacity: $P_{cap} = F_{cd} \cdot A_g$. Ensure applied load $P \le P_{cap}$.

---

## 3. Foundation & Geotechnical Questions

### Q4: "Walk me through how you evaluate uplift resistance for a 400 kV tower pad-chimney foundation in coastal Gujarat with a high water table."
**Structured Answer Framework:**
- **Engineering Principle:** Inverted Frustum of Earth Pyramid Method (IS 4091).
- **Step-by-Step Execution:**
  1. **Identify Geotechnical Boundaries:** Note GWT depth. In coastal Jamnagar, assume GWT rises to Ground Level during monsoons.
  2. **Submerged Unit Weight:** Because soil is submerged, effective unit weight is $\gamma' = \gamma_{sat} - \gamma_w \approx 19.5 - 9.81 = 9.69\text{ kN/m}^3$ ($50\%$ drop compared to dry soil).
  3. **Frustum Spread Angle ($\theta$):** Under submerged conditions, reduce $\theta$ from standard $20^\circ$ to $10^\circ - 12^\circ$ due to loss of apparent cohesion.
  4. **Volume Integration:** Calculate inverted truncated pyramid volume $V_{total}$ from pad base to ground level. Deduct concrete volume $V_c$.
  5. **Total Resisting Force:**
     $$U_{cap} = V_c (\gamma_c - \gamma_w) + (V_{total} - V_c) \gamma'$$
  6. **Safety Factor Check:** Compute $FS = U_{cap} / P_{uplift}$. Must achieve $FS \ge 1.50$ (Normal) or $\ge 1.20$ (Broken Wire). If $FS < 1.2$, widen the pad base or switch to bored cast-in-situ pile groups.
