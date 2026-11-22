# Case Study 2: Sag-Tension & Thermal Clearance Evaluation

> **Scope:** Synthetic full-span sag-tension analysis for a 400 kV line spanning a national highway crossing `[PRACTICE]`.

---

## 1. Design Inputs & Project Constraints
- **Conductor:** Twin bundle ACSR Moose ($d = 31.77\text{ mm}, w_c = 19.66\text{ N/m}$, UTS $= 161.2\text{ kN}$, $E = 68.6\text{ GPa}$, $\alpha = 19.3 \times 10^{-6}/^\circ\text{C}$).
- **Span Length:** $L = 420\text{ m}$ (Highway crossing between Tower 44 and Tower 45).
- **Support Elevations:** Level ground; cross-arm conductor attachment height $H = 38.0\text{ m}$.
- **Highway Elevation:** Ground at highway crown is at $Z = 0.0\text{ m}$.
- **CEA Statutory Requirement (Reg. 60):** Vertical clearance above highway surface $\ge 14.0\text{ m}$.
- **Weather Condition 1 (Everyday Stringing):** $t_1 = 20^\circ\text{C}$, still air, Tension $T_1 = 35.0\text{ kN}$ ($21.7\%$ UTS).
- **Weather Condition 2 (Maximum Conductor Temperature):** $t_2 = 85^\circ\text{C}$, still air.

---

## 2. Engineering Solution Steps

### Step 1: Initial Sag at 20°C
$$S_1 = \frac{w_c L^2}{8 T_1} = \frac{19.66 \times (420)^2}{8 \times 35,000} = \frac{3,468,024}{280,000} = 12.386\text{ m}$$

### Step 2: Solve Cubic Change of State Equation for Hot Tension ($T_2$ at 85°C)
Conductor cross-sectional area $A = 597\text{ mm}^2$.
- Temperature change: $\Delta t = 85 - 20 = 65^\circ\text{C}$.
- Conductor axial rigidity: $A E = 597 \times 68,600 = 40,954,200\text{ N} = 4.0954 \times 10^7\text{ N}$.
- Thermal expansion force parameter:
  $$\alpha \Delta t A E = (19.3 \times 10^{-6}) \times 65 \times 40,954,200 = 51,377\text{ N}$$
- Elastic geometric constant:
  $$C = \frac{w_c^2 L^2 A E}{24} = \frac{(19.66)^2 \times (420)^2 \times 40,954,200}{24} = \frac{68,181,352 \times 40,954,200}{24} = 1.16346 \times 10^{14}\text{ N}^3$$
- State 1 elastic sag parameter:
  $$\frac{C}{T_1^2} = \frac{1.16346 \times 10^{14}}{(35,000)^2} = \frac{1.16346 \times 10^{14}}{1.225 \times 10^9} = 94,976\text{ N}$$
- Constant coefficient in bracket:
  $$K = \alpha \Delta t A E + \frac{C}{T_1^2} - T_1 = 51,377 + 94,976 - 35,000 = 111,353\text{ N}$$
- Governing cubic equation:
  $$T_2^3 + 111,353 T_2^2 - 1.16346 \times 10^{14} = 0$$
- Solving numerically for the positive real root:
  $$T_2 = 28,811\text{ N} \approx 28.81\text{ kN}$$

### Step 3: Maximum Sag at 85°C
$$S_2 = \frac{w_c L^2}{8 T_2} = \frac{19.66 \times (420)^2}{8 \times 28,811} = \frac{3,468,024}{230,488} = 15.046\text{ m} \approx 15.05\text{ m}$$

### Step 4: Highway Clearance Check
- Conductor lowest point above highway crown:
  $$h_{clearance} = H - S_2 = 38.000\text{ m} - 15.046\text{ m} = 22.954\text{ m}$$
- Compare with CEA Regulation 60 highway requirement ($14.0\text{ m}$):
  $$h_{clearance} = 22.954\text{ m} > 14.000\text{ m} \quad \text{[COMPLIANT with 8.954 m safety margin]}$$
