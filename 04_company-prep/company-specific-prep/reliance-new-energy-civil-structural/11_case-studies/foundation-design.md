# Case Study 3: Tower Foundation Uplift & Sizing in Coastal Clay

> **Scope:** Practical engineering design of a pad-and-chimney foundation and engineered transition to a 3-pile group in soft coastal clay `[PRACTICE]`.

---

## 1. Design Inputs & Geotechnical Profile
- **Tower Type:** 765 kV Double-Circuit Suspension Tower.
- **Ultimate Design Reactions at Chimney Top:**
  - Net Uplift Force: $P_{uplift} = 720.0\text{ kN}$.
  - Downward Compression: $P_{comp} = 1,150.0\text{ kN}$.
  - Horizontal Base Shear: $H = 95.0\text{ kN}$.
- **Subsurface Conditions:**
  - Saturated coastal silty clay, submerged density $\gamma' = 8.5\text{ kN/m}^3$.
  - Groundwater table at natural ground surface ($GWT = 0.0\text{ m}$).
  - Safe Bearing Capacity: $SBC = 180\text{ kPa}$.
  - Frustum spread angle in submerged clay: $\theta = 12^\circ$ ($\tan 12^\circ = 0.2126$).
- **Trial Sizing (Pad Footing):**
  - Depth $D = 3.6\text{ m}$.
  - Square Pad: $B \times B = 3.4\text{ m} \times 3.4\text{ m}$, thickness $t_p = 0.60\text{ m}$.
  - Chimney: $0.65\text{ m} \times 0.65\text{ m}$, height $h_c = 3.0\text{ m}$.

---

## 2. Pad Footing Evaluation & Failure Demonstration

### Step 1: Submerged Foundation Concrete Weight ($W_c'$)
- Pad Volume: $V_p = 3.4 \times 3.4 \times 0.60 = 6.936\text{ m}^3$.
- Chimney Volume: $V_{ch} = 0.65 \times 0.65 \times 3.00 = 1.268\text{ m}^3$.
- Total Concrete Volume: $V_c = 8.204\text{ m}^3$.
- Submerged Concrete Weight:
  $$W_c' = 8.204\text{ m}^3 \times (24.0 - 9.81)\text{ kN/m}^3 = 8.204 \times 14.19 = 116.41\text{ kN}$$

### Step 2: Resisting Submerged Soil Weight ($W_s'$)
- Bottom width: $B_0 = 3.4\text{ m}$.
- Top width at ground level:
  $$B_{top} = 3.4 + 2(3.6)(\tan 12^\circ) = 3.4 + 2(3.6)(0.2126) = 3.4 + 1.53 = 4.93\text{ m}$$
- Total Frustum Volume:
  $$V_{total} = \frac{3.6}{3} [(3.4)^2 + (4.93)^2 + (3.4 \times 4.93)] = 1.20 [11.56 + 24.30 + 16.76] = 1.20 \times 52.62 = 63.14\text{ m}^3$$
- Net Resisting Soil Volume: $V_s = 63.14 - 8.20 = 54.94\text{ m}^3$.
- Submerged Soil Weight:
  $$W_s' = 54.94\text{ m}^3 \times 8.5\text{ kN/m}^3 = 466.99\text{ kN}$$

### Step 3: Total Uplift Resistance & Deficit Check
$$U_{total} = W_c' + W_s' = 116.41 + 466.99 = 583.40\text{ kN}$$
- Compare with Applied Ultimate Uplift ($720\text{ kN}$):
  $$FS = \frac{583.40}{720.00} = 0.81 < 1.00 \quad \text{[INSUFFICIENT: PAD UNVIABLE]}$$

---

## 3. Redesign: Engineered 3-Bored Pile Group Solution

To overcome the low uplift resistance in coastal mudflats, an engineered **bored cast-in-situ pile foundation** is designed per IS 2911 (Part 1/Sec 2).

### Pile Group Configuration
- **Number of Piles:** $n = 3$ arranged in an equilateral triangle.
- **Pile Diameter:** $d = 800\text{ mm} = 0.80\text{ m}$.
- **Pile Length:** $L = 18.0\text{ m}$.
- **Spacing:** $s = 3 d = 2.40\text{ m}$ c/c.
- **Geotechnical Parameters:** Undrained shear strength $c_u = 35\text{ kPa}$, adhesion factor $\alpha = 0.60$.
- **Pile Cap:** Triangular RCC slab, thickness $t_{cap} = 900\text{ mm}$, Concrete Grade M35.

### Step 1: Single Pile Uplift Capacity ($Q_{tu,single}$)
- Unit skin friction: $f_s = \alpha \cdot c_u = 0.60 \times 35\text{ kPa} = 21.0\text{ kN/m}^2$.
- Shaft area: $A_s = \pi \cdot d \cdot L = \pi \times 0.80 \times 18.0 = 45.24\text{ m}^2$.
- Shaft skin pullout resistance:
  $$Q_{su} = f_s \cdot A_s = 21.0 \times 45.24 = 950.04\text{ kN}$$
- Submerged weight of single concrete pile:
  $$W_{pile}' = \frac{\pi}{4} (0.80)^2 \times 18.0 \times (24.0 - 9.81) = 9.048 \times 14.19 = 128.39\text{ kN}$$
- Total ultimate single pile uplift:
  $$Q_{tu,single} = 950.04 + 128.39 = 1,078.43\text{ kN}$$

### Step 2: Pile Group Uplift Capacity ($Q_{tu,group}$)
- Sum of individual piles: $\sum Q_{tu} = 3 \times 1,078.43 = 3,235.29\text{ kN}$.
- Block perimeter: $P_{group} = 3(2.4) + \pi(0.8) = 7.20 + 2.51 = 9.71\text{ m}$.
- Block surface resistance: $Q_{block} = 35.0 \times 9.71 \times 18.0 = 6,117.3\text{ kN}$.
- Governing group uplift capacity: $Q_{tu,gov} = 3,235.29\text{ kN}$.

### Step 3: Factor of Safety Verification
- Required Factor of Safety under ultimate loading per IS 2911: $FS \ge 2.0$ (Normal) and $\ge 1.5$ (Broken Wire).
- Available Factor of Safety against applied uplift ($720\text{ kN}$):
  $$FS = \frac{3,235.29\text{ kN}}{720.00\text{ kN}} = 4.49 \gg 2.00 \quad \text{[COMPLIANT WITH EXCELLENT SAFETY MARGIN]}$$

### Step 4: Downward Compression Capacity Check
- Ultimate end bearing ($N_c = 9$):
  $$Q_{bu} = 9 \cdot c_u \cdot A_b = 9 \times 35 \times \frac{\pi}{4}(0.80)^2 = 315 \times 0.5027 = 158.35\text{ kN}$$
- Single pile compression: $Q_{cu} = Q_{su} + Q_{bu} = 950.04 + 158.35 = 1,108.39\text{ kN}$.
- Total group capacity ($3$ piles): $Q_{c,group} = 3 \times 1,108.39 = 3,325.17\text{ kN}$.
- Allowable group load ($FS = 2.5$): $Q_{safe,comp} = 3,325.17 / 2.5 = 1,330.07\text{ kN} > P_{comp} = 1,150.0\text{ kN}$ **[PASSED]**.
