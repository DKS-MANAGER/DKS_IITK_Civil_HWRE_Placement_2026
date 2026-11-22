# Geotechnical & Foundation Engineering: Advanced Solved Numerical Problems

> **Scope:** Multi-layered soil geotechnical engineering calculations, Reese-Matlock non-dimensional lateral pile capacity, and deep rock anchor uplift pullout design `[STANDARD]` `[TEXTBOOK]`.

---

## Problem 1: Lateral Capacity & Deflection of Bored Cast-in-Situ Pile

### 1. Problem Statement
A $400\text{ kV}$ river-crossing tension tower leg is supported on a single large-diameter bored cast-in-situ reinforced concrete pile.  
Soil Profile:
- Uniform medium-dense alluvial sand from riverbed down to $25\text{ m}$.
- Submerged unit weight: $\gamma' = 10.0\text{ kN/m}^3$.
- Constant of horizontal subgrade reaction: $n_h = 12.0\text{ MN/m}^3 = 12000\text{ kN/m}^3$.
- Pile: Concrete M35 ($E_c = 5000 \sqrt{35} = 29580\text{ MPa} = 2.958 \times 10^7\text{ kN/m}^2$).
- Pile diameter: $d_p = 1.0\text{ m}$ (circular).
- Pile embedded length: $L = 18.0\text{ m}$.
- Boundary condition at pile top: Free head (pinned to tower stub).
- Factored horizontal shear at pile head: $H_u = 140.0\text{ kN}$.
- Factored vertical compressive load: $P_u = 1200.0\text{ kN}$.

**Required:**
1. Determine the characteristic stiffness length ($T$) of the pile-soil system.
2. Verify if the pile behaves as a long, flexible pile ($L \ge 4T$).
3. Compute the lateral ground-line deflection ($y_0$) under working shear ($H = H_u / 1.5 = 93.33\text{ kN}$) per IS 2911 (Part 1 / Sec 2).
4. Compute maximum bending moment ($M_{max}$) in the pile shaft.

### 2. Step-by-Step Solution

#### Step 1: Compute Pile Moment of Inertia ($I_p$)
For solid circular section of diameter $d_p = 1.0\text{ m}$:
$$I_p = \frac{\pi \cdot d_p^4}{64} = \frac{\pi \cdot (1.0)^4}{64} = \frac{3.14159}{64} = 0.04909\text{ m}^4$$
- Flexural Rigidity ($E_p I_p$):
  $$E_p I_p = (2.958 \times 10^7\text{ kN/m}^2) \cdot (0.04909\text{ m}^4) = 1.452 \times 10^6\text{ kN}\cdot\text{m}^2$$

#### Step 2: Compute Characteristic Length ($T$)
For linearly increasing soil modulus ($E_s = n_h \cdot z$) per IS 2911:
$$T = \left(\frac{E_p I_p}{n_h}\right)^{1/5}$$
Substitute values:
$$\frac{E_p I_p}{n_h} = \frac{1.452 \times 10^6\text{ kN}\cdot\text{m}^2}{12000\text{ kN/m}^3} = 121.0\text{ m}^5$$
$$T = (121.0)^{0.2} = 2.610\text{ m}$$

#### Step 3: Check Flexibility Ratio
$$L = 18.0\text{ m}$$
$$4 T = 4 \cdot 2.610\text{ m} = 10.44\text{ m}$$
Because $L = 18.0\text{ m} > 4 T = 10.44\text{ m}$, the pile behaves as an **infinitely long, flexible pile**. Ground-line deflections and bending moments are entirely independent of pile toe boundary conditions.

#### Step 4: Compute Lateral Deflection at Ground Line ($y_0$)
Per Reese-Matlock non-dimensional solutions and IS 2911 (Part 1 / Sec 2) Appendix C:
For a free-head pile carrying lateral force $H$ at ground line ($e = 0$):
$$y_0 = A_y \cdot \frac{H \cdot T^3}{E_p I_p}$$
where non-dimensional coefficient $A_y = 2.435$ at $z = 0$.
Substitute working shear $H = 93.33\text{ kN}$:
$$T^3 = (2.610)^3 = 17.779\text{ m}^3$$
$$y_0 = 2.435 \cdot \frac{93.33\text{ kN} \cdot 17.779\text{ m}^3}{1.452 \times 10^6\text{ kN}\cdot\text{m}^2} = 2.435 \cdot \frac{1659.3}{1.452 \times 10^6} = 2.435 \cdot (0.0011428) = 0.00278\text{ m} = \mathbf{2.78\text{ mm}}$$
- Permissible limit per IS 2911: Allowable deflection $= 5.0\text{ mm}$.
  $$y_0 = 2.78\text{ mm} \le 5.0\text{ mm} \quad (\mathbf{SAFE})$$

#### Step 5: Compute Maximum Bending Moment in Pile Shaft ($M_{max}$)
Under factored shear $H_u = 140.0\text{ kN}$:
$$M(z) = A_m \cdot H_u \cdot T$$
Maximum non-dimensional moment coefficient $A_m = 0.772$ at depth $z = 1.3 T \approx 3.4\text{ m}$:
$$M_{max} = 0.772 \cdot 140.0\text{ kN} \cdot 2.610\text{ m} = \mathbf{282.1\text{ kN}\cdot\text{m}}$$
The pile reinforcement must be designed as a circular column subjected to factored axial compression $P_u = 1200\text{ kN}$ and bending moment $M_u = 282.1\text{ kN}\cdot\text{m}$.

---

## Problem 2: Rock Anchor Uplift Capacity Verification

### 1. Problem Statement
A transmission tower located on hard basalt rock ($RQD = 75\%$, rock mass density $\gamma_{rock} = 25.0\text{ kN/m}^3$) resists factored leg uplift $T_u = 850.0\text{ kN}$.  
A concrete footing block ($1.8\text{ m} \times 1.8\text{ m} \times 1.2\text{ m}$ deep) is anchored into rock using 4 high-tensile steel anchors (Fe 500 rebar, $32\text{ mm}$ dia, drill hole dia $d_h = 90\text{ mm}$).  
Given parameters:
- Ultimate bond stress between cement grout and sound basalt: $\tau_{bond} = 1.20\text{ MPa} = 1200\text{ kPa}$.
- Factor of safety required on grout bond: $FoS_{bond} = 2.0$.
- Rock mass failure cone angle with vertical: $\theta_{rock} = 45^{\circ}$.
- Required embedment depth of rock anchors: $L_a = 3.50\text{ m}$.

**Required:**
1. Check tensile capacity of the 4 steel anchor bars.
2. Check grout-to-rock interface shear bond capacity.
3. Check rock mass cone pullout weight capacity.

### 2. Step-by-Step Solution

#### Step 1: Steel Anchor Tensile Capacity
Total steel area for 4 nos. $32\text{ mm}$ bars:
$$A_{st} = 4 \cdot \frac{\pi \cdot (32)^2}{4} = 4 \cdot 804.2 = 3217\text{ mm}^2$$
Design tensile strength ($\gamma_m = 1.15$):
$$P_{steel,cap} = \frac{f_y}{\gamma_m} \cdot A_{st} = \frac{500\text{ N/mm}^2}{1.15} \cdot 3217\text{ mm}^2 = 434.78 \cdot 3217 = 1398700\text{ N} = 1398.7\text{ kN}$$
$$P_{steel,cap} = 1398.7\text{ kN} > T_u = 850.0\text{ kN} \quad (\mathbf{SAFE! \ FoS = 1.65})$$

#### Step 2: Grout-to-Rock Interface Bond Capacity
Drill hole diameter $d_h = 90\text{ mm} = 0.090\text{ m}$. Embedment length $L_a = 3.50\text{ m}$.
Surface area per hole:
$$A_{surf} = \pi \cdot d_h \cdot L_a = \pi \cdot 0.090 \cdot 3.50 = 0.9896\text{ m}^2$$
For 4 holes: Total bond area $A_{bond,total} = 4 \cdot 0.9896 = 3.958\text{ m}^2$.
Ultimate bond resistance:
$$P_{bond,ult} = \tau_{bond} \cdot A_{bond,total} = 1200\text{ kN/m}^2 \cdot 3.958\text{ m}^2 = 4750\text{ kN}$$
Allowable bond capacity ($FoS = 2.0$):
$$P_{bond,allow} = \frac{4750}{2.0} = 2375\text{ kN}$$
$$P_{bond,allow} = 2375\text{ kN} \gg T_u = 850.0\text{ kN} \quad (\mathbf{SAFE})$$

#### Step 3: Rock Mass Cone Pullout Weight
When anchors are spaced closely, the 4 anchors pull out a unified truncated inverted rock pyramid inclined at $\theta = 45^{\circ}$.
Footing block width $b_0 = 1.8\text{ m}$, anchor depth $L_a = 3.5\text{ m}$.
For $\theta = 45^{\circ}$, $\tan(45^{\circ}) = 1.0$:
$$V_{rock} = L_a \cdot b_0^2 + 2 b_0 L_a^2 + \frac{4}{3} L_a^3$$
$$L_a \cdot b_0^2 = 3.5 \cdot (1.8)^2 = 3.5 \cdot 3.24 = 11.34\text{ m}^3$$
$$2 b_0 L_a^2 = 2 \cdot 1.8 \cdot (3.5)^2 = 3.6 \cdot 12.25 = 44.10\text{ m}^3$$
$$\frac{4}{3} L_a^3 = 1.3333 \cdot (3.5)^3 = 1.3333 \cdot 42.875 = 57.17\text{ m}^3$$
$$V_{rock} = 11.34 + 44.10 + 57.17 = 112.61\text{ m}^3$$
Rock Mass Gravity Weight:
$$W_{rock} = 112.61\text{ m}^3 \cdot 25.0\text{ kN/m}^3 = \mathbf{2815\text{ kN}}$$
Factored rock uplift capacity:
$$U_{rock} = W_{rock} + W_{conc} = 2815 + (1.8 \cdot 1.8 \cdot 1.2 \cdot 24.0) = 2815 + 93.3 = 2908.3\text{ kN}$$
$$U_{rock} = 2908.3\text{ kN} \gg T_u = 850.0\text{ kN} \quad (\mathbf{EXCEPTIONALLY \ SAFE})$$

---

## 3. Summary of Geotechnical Benchmarks
| Benchmark Problem | Governing Standard | Critical Result | Verification Status |
|---|---|---|---|
| **Lateral Pile Capacity (1m Bored Pile)** | IS 2911 (Reese-Matlock) | $y_0 = 2.78\text{ mm} \le 5.0\text{ mm}$; $M_{max} = 282\text{ kNm}$ | Verified compliant with IS 2911 |
| **Rock Anchor Pullout (Basalt Rock)** | IS 4091 / IS 11309 | $U_{rock} = 2908\text{ kN} \gg 850\text{ kN}$ | Governed by steel tensile capacity |
