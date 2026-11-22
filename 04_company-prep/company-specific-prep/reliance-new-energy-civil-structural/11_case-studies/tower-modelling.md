# Case Study 1: Simplified 3D Transmission Tower Structural Model

> **Scope:** Synthetic end-to-end structural modeling of a 400 kV single-circuit waist-type lattice tower (Geometry, Sections, Load Cases, Reactions, Manual Check) `[PRACTICE]`.

---

## 1. Problem Statement & Synthetic Model Inputs
- **Structure:** 400 kV single-circuit waist-type self-supporting lattice tower.
- **Total Height:** $H = 36.0\text{ m}$.
- **Base Footing Dimensions:** Square base $B \times B = 8.0\text{ m} \times 8.0\text{ m}$ (Nodes 1, 2, 3, 4 at elevation $Z = 0.0\text{ m}$).
- **Waist Section:** Elevation $Z = 20.0\text{ m}$, width $b_w = 2.4\text{ m} \times 2.4\text{ m}$ (Nodes 5, 6, 7, 8).
- **Cross-Arm Tip:** Elevation $Z = 36.0\text{ m}$, width $b_{top} = 12.0\text{ m}$ transverse (Nodes 9, 10).
- **Structural Steel:** Grade E250 ($f_y = 250\text{ MPa}, E = 200\text{ GPa}$).
  - Leg members: ISA $150 \times 150 \times 12$ ($A = 34.6\text{ cm}^2, r_x = 4.62\text{ cm}, r_v = 2.95\text{ cm}$).
  - Web diagonals: ISA $90 \times 90 \times 8$ ($A = 13.8\text{ cm}^2, r_v = 1.76\text{ cm}$).
- **Load Case (Transverse Wind Normal to Line):**
  - Transverse wind force at cross-arm tips: $F_{x,9} = F_{x,10} = 40.0\text{ kN}$ ($80.0\text{ kN}$ total).
  - Vertical dead load from conductors/insulators: $F_{z,9} = F_{z,10} = -60.0\text{ kN}$ ($-120.0\text{ kN}$ total).
  - Distributed wind on tower body: $V_{body} = 50.0\text{ kN}$ acting at centroid $Z = 16.0\text{ m}$.
  - Superstructure self-weight: $W_{self} = 80.0\text{ kN}$.

---

## 2. Analysis & Equilibrium Solution

### Step 1: Base Overturning Moment ($M_{OT}$)
$$M_{OT} = (80.0\text{ kN} \times 36.0\text{ m}) + (50.0\text{ kN} \times 16.0\text{ m}) = 2,880 + 800 = 3,680\text{ kN}\cdot\text{m}$$

### Step 2: Total Base Vertical Force ($W_{total}$)
$$W_{total} = W_{self} + W_{conductors} = 80.0 + 120.0 = 200.0\text{ kN} \quad (\text{downward})$$

### Step 3: Leg Base Support Reactions (4 Pinned Legs)
- Base width $B = 8.0\text{ m}$. Lever arm between windward and leeward leg pairs $= 8.0\text{ m}$.
- Push-pull couple per leg pair:
  $$F_{couple} = \frac{M_{OT}}{2 \cdot B} = \frac{3,680}{2 \times 8.0} = \frac{3,680}{16.0} = 230.0\text{ kN}$$
- Dead load per leg:
  $$P_{dead} = \frac{W_{total}}{4} = \frac{200.0}{4} = 50.0\text{ kN} \quad (\text{compression})$$
- **Leeward Legs (Nodes 2 & 3):**
  $$P_{comp} = P_{dead} + F_{couple} = 50.0 + 230.0 = 280.0\text{ kN} \quad (\text{Compression})$$
- **Windward Legs (Nodes 1 & 4):**
  $$P_{uplift} = -P_{dead} + F_{couple} = -50.0 + 230.0 = +180.0\text{ kN} \quad (\text{Net Uplift})$$

---

## 3. Leg Member Capacity Check (IS 802)
- Applied axial compression on leg: $P = 280.0\text{ kN}$.
- Leg length between braced panel points: $L = 3.0\text{ m} = 3,000\text{ mm}$.
- Minor radius of gyration $r_v = 29.5\text{ mm} \implies \lambda = 3,000 / 29.5 = 101.7 \le 120$ **[PASSED]**.
- Allowable stress for $\lambda = 101.7$:
  $$F_{cd} = \left[1 - 0.5 \left(\frac{101.7}{126}\right)^2\right] \times 250 = [1 - 0.5(0.651)] \times 250 = [1 - 0.326] \times 250 = 168.5\text{ MPa}$$
- Capacity: $P_{cap} = 168.5\text{ N/mm}^2 \times 3,460\text{ mm}^2 = 583.0\text{ kN}$.
- Utilization Ratio: $\frac{280.0}{583.0} = 0.48 < 1.00$ **[SAFE & OPTIMAL]**.
