# Reinforced Concrete Design for Transmission Foundations (IS 456:2000)

> **Scope:** Advanced Limit State Design (ULS & SLS) of reinforced concrete transmission tower footings, chimneys, and pile caps per IS 456:2000; reverse upward cantilever flexure under soil frustum pullout; one-way and two-way punching shear; surface crack width calculation per Annex F; and coastal durability detailing `[STANDARD]` `[OFFICIAL]`.

---

## 1. Learning Objectives
- Master the application of Limit State Design (ULS and SLS) specifically to transmission tower footings subjected to net axial tension.
- Formulate the mathematical derivation for reverse upward cantilever pad bending induced by soil frustum pullout.
- Verify one-way beam shear (IS 456 Table 19) and two-way punching shear at critical chimney-pad interfaces.
- Calculate surface crack widths ($w_{cr}$) using the non-linear strain compatibility equations of IS 456:2000 Annex F.
- Solve complete numerical design problems with full SI units, intermediate checks, and code-clause traceability.

---

## 2. Engineering Fundamentals
Reinforced concrete footings in transmission line infrastructure operate under structural boundary conditions that fundamentally diverge from conventional building foundations:
1. **Net Tensile Stress State:** When resisting windward tower leg uplift, the entire reinforced concrete chimney cross-section is placed under **net axial tension** ($P_u = T_u$). Tensile strain induces through-cracking of the concrete cover; the tensile load must be transferred entirely across the internal rebar cage without bond slip.
2. **Reverse Cantilever Flexural Action:** Under leg compression ($C_u$), the pad deflects upward under subgrade soil contact pressure (bottom steel in tension). Under leg uplift ($T_u$), the base pad deflects downward relative to the upward-pulling chimney, bending upward in double-cantilever action resisted by the heavy overlying soil frustum (top steel in tension). **Top reinforcement steel is structurally mandatory.**
3. **Severe Durability Exposure:** Tower footings are buried directly in unconditioned, aggressively fluctuating subsoils subject to seasonal flooding, agricultural fertilizers, chlorides, and sulfates, mandating rigorous crack width control ($w_{cr} \le 0.20\text{ mm}$) per IS 456.

```
PAD FOOTING DUAL BENDING MODES:
 A. UNDER LEG COMPRESSION (C_u):             B. UNDER LEG UPLIFT (T_u):
          │   [Chimney Downward]                       ▲   [Chimney Upward]
          ▼                                            │
   ───────┬───────                               ───────┴───────
   ◄──    │    ──►  Bottom tension               ──►    │    ◄──  Top tension
   ═══════╪═══════  (Bottom mat resists)         ═══════╪═══════  (Top mat resists)
     ▲ ▲ ▲ ▲ ▲ ▲                                   ▼ ▼ ▼ ▼ ▼ ▼
   [Soil Bearing Pressure Upward]                [Soil Frustum Weight Downward]
```

---

## 3. Governing Code Formulations (IS 456:2000)

### A. Limiting Moment of Resistance ($M_{u,lim}$)
For balanced singly reinforced rectangular sections with Fe 500 steel:
$$M_{u,lim} = 0.133 \cdot f_{ck} \cdot b \cdot d^2$$
For sections where $M_u \le M_{u,lim}$ (under-reinforced design):
$$M_u = 0.87 \cdot f_y \cdot A_{st} \cdot d \left(1 - \frac{A_{st} \cdot f_y}{b \cdot d \cdot f_{ck}}\right)$$
Solving the quadratic equation yields the required tensile reinforcement area:
$$A_{st} = \frac{0.5 \cdot f_{ck}}{f_y} \left[1 - \sqrt{1 - \frac{4.6 \cdot M_u}{f_{ck} \cdot b \cdot d^2}}\right] \cdot b \cdot d$$
- **Minimum Reinforcement in Slabs (Clause 26.5.2.1):**
  $$A_{st,min} \ge 0.12\% \cdot b \cdot D \quad (\text{for HYSD / TMT Fe 500 steel})$$

---

### B. One-Way Flexural Shear Verification (Clause 40 & Table 19)
The critical section for one-way beam shear is located at a distance $d$ (effective depth) from the face of the concrete chimney:
$$\tau_v = \frac{V_u}{b \cdot d} \le k \cdot \tau_c$$
where:
- $V_u$: Factored shear force acting across the full pad width $b$ at distance $d$ from the chimney face.
- $\tau_c$: Design shear strength of concrete obtained from IS 456 Table 19 based on percentage steel $p_t = \frac{100 A_{st}}{b \cdot d}$ and concrete grade $f_{ck}$:
  $$\tau_c = \frac{0.85 \sqrt{0.8 f_{ck}} (\sqrt{1 + 5\beta} - 1)}{6\beta}, \quad \text{where } \beta = \frac{0.8 f_{ck}}{6.89 p_t}$$
- $k$: Depth factor for slabs (Clause 40.2.1.1); for overall pad thickness $D \ge 300\text{ mm}$, $k = 1.00$.

---

### C. Two-Way (Punching) Shear Verification (Clause 31.6)
The critical shear perimeter ($b_0$) is located at a distance $d/2$ from the perimeter of the concrete chimney:
$$b_0 = 4 \cdot (c_w + d)$$
where $c_w$ is the chimney width and $d$ is effective pad depth.
- Nominal Punching Shear Stress:
  $$\tau_v = \frac{V_{punch}}{b_0 \cdot d}$$
- Permissible Punching Shear Strength:
  $$\tau_{c,perm} = k_s \cdot \tau_c$$
  where:
  $$\tau_c = 0.25 \sqrt{f_{ck}}$$
  $$k_s = \min\left(0.5 + \frac{c_w}{c_w}, 1.0\right) = 1.0 \quad (\text{for square chimneys})$$
  $$\tau_v \le 0.25 \sqrt{f_{ck}}$$

---

### D. Crack Width Calculation per IS 456:2000 Annex F
In aggressive subsoil environments, surface crack width $w_{cr}$ must not exceed statutory durability limits:
$$w_{cr} \le 0.20\text{ mm} \quad (\text{Moderate / Severe Exposure})$$
$$w_{cr} \le 0.10\text{ mm} \quad (\text{Very Severe / Coastal Marine Exposure})$$
The design surface crack width is given by:
$$w_{cr} = \frac{3 \cdot a_{cr} \cdot \epsilon_m}{1 + 2 \left(\frac{a_{cr} - c_{min}}{h - x}\right)}$$
where:
- $a_{cr}$: Distance from the point considered to the surface of the nearest longitudinal bar ($\text{mm}$).
- $c_{min}$: Minimum clear cover to the longitudinal rebar ($\text{mm}$).
- $h$: Overall thickness of the concrete section ($\text{mm}$).
- $x$: Depth of the neutral axis from the compression face ($\text{mm}$).
- $\epsilon_m$: Average tensile strain at the level where cracking is being assessed:
  $$\epsilon_m = \epsilon_1 - \frac{b \cdot (h - x) \cdot (a' - x)}{3 E_s \cdot A_{st} \cdot (d - x)}$$
  $$\epsilon_1 = \left(\frac{\sigma_s}{E_s}\right) \cdot \left(\frac{h - x}{d - x}\right)$$

---

## 4. Fully Worked RCC Foundation Design Numerical Problem

### Problem Statement
Design the reinforced concrete base pad and chimney for a $400\text{ kV}$ Double-Circuit Type B Tension Tower footing subjected to extreme uplift and compression loadings per IS 456:2000 and IS 4091:1979.  
Design Parameters:
- Maximum Factored Uplift: $T_u = 580.0\text{ kN}$
- Maximum Factored Compression: $C_u = 760.0\text{ kN}$
- Factored Lateral Shear at Chimney Top: $V_u = 95.0\text{ kN}$
- Base Pad Dimensions: Square $B = 2.60\text{ m} \times 2.60\text{ m}$, Overall thickness $t_p = 450\text{ mm}$
- Concrete Chimney: Square $c_w = 600\text{ mm} \times 600\text{ mm}$, Height $h_c = 2850\text{ mm}$
- Soil Properties: $\gamma_{bulk} = 18.0\text{ kN/m}^3, \theta = 25^{\circ}$, Foundation depth $D = 3.00\text{ m}$
- Materials: Concrete Grade M25 ($f_{ck} = 25\text{ MPa}$), Rebar Grade Fe 500 ($f_y = 500\text{ MPa}, E_s = 2.0 \times 10^5\text{ MPa}$)
- Clear Cover: $c = 50\text{ mm}$ (Pad), $50\text{ mm}$ (Chimney)

**Perform:**
1. Pad flexural design for bottom reinforcement (under $C_u$).
2. Pad flexural design for top reinforcement (under $T_u$ and soil frustum weight).
3. One-way shear check at distance $d$ from chimney face.
4. Two-way punching shear check at distance $d/2$ from chimney face.
5. Chimney vertical tie reinforcement and shear stirrup design.
6. Crack width calculation per Annex F under working service load.

---

### Step-by-Step Structural Design Solution

#### Step 1: Effective Depth and Geometric Parameters
- Overall pad thickness: $D_{pad} = 450\text{ mm}$.
- Assuming $16\text{ mm}$ dia bars with $50\text{ mm}$ clear cover:
  $$d = 450 - 50 - \frac{16}{2} = 450 - 58 = \mathbf{392\text{ mm}}$$
- Pad projection beyond chimney face:
  $$a = \frac{B - c_w}{2} = \frac{2600\text{ mm} - 600\text{ mm}}{2} = \mathbf{1000\text{ mm}} = \mathbf{1.00\text{ m}}$$

#### Step 2: Pad Bottom Reinforcement Design (Leg Compression $C_u = 760\text{ kN}$)
- Total factored downward load including concrete and soil:
  $$P_{total} = 760.0 + 1.5 \cdot (W_{conc} + W_{soil}) \approx 1150\text{ kN}$$
- Factored net upward soil pressure:
  $$q_u = \frac{P_{total}}{B^2} = \frac{1150\text{ kN}}{(2.60\text{ m})^2} = \mathbf{170.1\text{ kN/m}^2} = \mathbf{0.1701\text{ N/mm}^2}$$
- Cantilever Bending Moment at Chimney Face ($a = 1.00\text{ m}$):
  $$M_{u,comp} = \frac{q_u \cdot a^2}{2} \cdot B = \frac{170.1 \cdot (1.00)^2}{2} \cdot 2.60 = 85.05 \cdot 2.60 = \mathbf{221.13\text{ kN}\cdot\text{m}}$$
- Limiting Moment Capacity ($M_{u,lim}$ for Fe 500, M25):
  $$M_{u,lim} = 0.133 \cdot f_{ck} \cdot B \cdot d^2 = 0.133 \cdot 25 \cdot 2600 \cdot (392)^2 = 8645 \cdot 153664 = 1.328 \times 10^9\text{ N}\cdot\text{mm} = 1328\text{ kN}\cdot\text{m}$$
  $$M_{u,comp} = 221.13\text{ kN}\cdot\text{m} \ll M_{u,lim} = 1328\text{ kN}\cdot\text{m} \quad (\text{Heavily Under-Reinforced})$$
- Required Tensile Steel Area ($A_{st,bottom}$):
  $$\frac{M_u}{f_{ck} b d^2} = \frac{221.13 \times 10^6}{25 \cdot 2600 \cdot (392)^2} = \frac{221.13 \times 10^6}{9.988 \times 10^9} = 0.02214$$
  $$A_{st} = \frac{0.5 \cdot 25}{500} \left[1 - \sqrt{1 - 4.6(0.02214)}\right] \cdot 2600 \cdot 392 = 0.025 \cdot [1 - \sqrt{1 - 0.1018}] \cdot 1,019,200$$
  $$A_{st} = 0.025 \cdot [1 - 0.9477] \cdot 1,019,200 = 0.025 \cdot 0.05227 \cdot 1,019,200 = \mathbf{1331.7\text{ mm}^2}$$
- Minimum Steel Check ($0.12\%$ of $b \cdot D$):
  $$A_{st,min} = 0.0012 \cdot 2600 \cdot 450 = \mathbf{1404.0\text{ mm}^2}$$
  Since $A_{st} < A_{st,min}$, provide **$A_{st,provided} \ge 1404\text{ mm}^2$**.
- Provide **14 nos. 12 mm dia Fe 500 bars** in each direction ($A_{st} = 14 \times 113 = \mathbf{1582\text{ mm}^2}$ @ $180\text{ mm}$ c/c).

#### Step 3: Pad Top Reinforcement Design (Leg Uplift $T_u = 580\text{ kN}$)
Under uplift, the chimney pulls upward with $T_u = 580\text{ kN}$, resisted by the downward weight of the concrete pad and overlying soil frustum.
- Total factored downward frustum load acting on the pad wings:
  $$W_{frust,u} = 1.5 \cdot (W_{soil} + W_{pad}) \approx 720\text{ kN}$$
- Equivalent downward load intensity on pad projection:
  $$w_u = \frac{720.0\text{ kN}}{B^2 - c_w^2} = \frac{720.0}{(2.60)^2 - (0.60)^2} = \frac{720.0}{6.76 - 0.36} = \frac{720.0}{6.40} = \mathbf{112.5\text{ kN/m}^2}$$
- Reverse Cantilever Moment at Chimney Face ($a = 1.00\text{ m}$):
  $$M_{u,uplift} = \frac{w_u \cdot a^2}{2} \cdot B = \frac{112.5 \cdot (1.00)^2}{2} \cdot 2.60 = 56.25 \cdot 2.60 = \mathbf{146.25\text{ kN}\cdot\text{m}}$$
- Required Top Steel:
  $$A_{st} = \frac{0.5 \cdot 25}{500} \left[1 - \sqrt{1 - \frac{4.6 \cdot 146.25 \times 10^6}{25 \cdot 2600 \cdot (392)^2}}\right] \cdot 2600 \cdot 392 = \mathbf{865\text{ mm}^2}$$
- Governed by minimum steel $A_{st,min} = 1404\text{ mm}^2$.
- Provide **14 nos. 12 mm dia Fe 500 bars** in each direction as top mesh ($A_{st} = \mathbf{1582\text{ mm}^2}$).

#### Step 4: One-Way Beam Shear Check
Critical section located at distance $d = 392\text{ mm} = 0.392\text{ m}$ from chimney face:
- Shear span remaining:
  $$x_v = a - d = 1.00\text{ m} - 0.392\text{ m} = \mathbf{0.608\text{ m}}$$
- Factored Shear Force ($V_u$):
  $$V_u = q_u \cdot B \cdot x_v = 170.1\text{ kN/m}^2 \cdot 2.60\text{ m} \cdot 0.608\text{ m} = \mathbf{268.9\text{ kN}} = 268,900\text{ N}$$
- Nominal Shear Stress:
  $$\tau_v = \frac{V_u}{B \cdot d} = \frac{268,900\text{ N}}{2600\text{ mm} \cdot 392\text{ mm}} = \frac{268,900}{1,019,200} = \mathbf{0.264\text{ N/mm}^2}$$
- Design Shear Strength ($\tau_c$ per IS 456 Table 19):
  $$p_t = \frac{100 \cdot A_{st}}{B \cdot d} = \frac{100 \cdot 1582}{2600 \cdot 392} = \frac{158200}{1,019,200} = \mathbf{0.155\%}$$
  For M25 concrete and $p_t = 0.155\%$, Table 19 gives:
  $$\tau_c = \mathbf{0.292\text{ N/mm}^2}$$
- Shear Check:
  $$\tau_v = 0.264\text{ N/mm}^2 < \tau_c = 0.292\text{ N/mm}^2 \quad (\mathbf{SAFE! \ Utilization = 90.4\%})$$

#### Step 5: Two-Way Punching Shear Verification
Critical perimeter at $d/2 = 392 / 2 = 196\text{ mm}$ from chimney face:
- Chimney size $c_w = 600\text{ mm}$.
- Side of punching square:
  $$b_p = c_w + d = 600 + 392 = 992\text{ mm} = 0.992\text{ m}$$
- Critical Punching Perimeter ($b_0$):
  $$b_0 = 4 \cdot b_p = 4 \cdot 992 = \mathbf{3968\text{ mm}}$$
- Punching Area: $A_p = (0.992)^2 = 0.984\text{ m}^2$.
- Upward net soil load causing punching:
  $$V_{punch} = q_u \cdot (B^2 - A_p) = 170.1 \cdot (6.76 - 0.984) = 170.1 \cdot 5.776 = \mathbf{982.5\text{ kN}} = 982,500\text{ N}$$
- Nominal Punching Shear Stress:
  $$\tau_v = \frac{V_{punch}}{b_0 \cdot d} = \frac{982,500\text{ N}}{3968\text{ mm} \cdot 392\text{ mm}} = \frac{982,500}{1,555,456} = \mathbf{0.632\text{ N/mm}^2}$$
- Permissible Punching Shear Strength:
  $$\tau_{c,perm} = 0.25 \sqrt{f_{ck}} = 0.25 \sqrt{25.0} = 0.25 \cdot 5.0 = \mathbf{1.25\text{ N/mm}^2}$$
- Punching Check:
  $$\tau_v = 0.632\text{ N/mm}^2 \le \tau_{c,perm} = 1.25\text{ N/mm}^2 \quad (\mathbf{SAFE! \ Factor \ of \ Safety = 1.98})$$

#### Step 6: Chimney Structural Reinforcement Design
Under factored uplift $T_u = 580.0\text{ kN}$ and transverse shear $V_u = 95.0\text{ kN}$:
- Direct Tensile Force: $P_u = 580.0\text{ kN}$.
- Flexural Bending Moment at Chimney Base:
  $$M_u = V_u \cdot h_c = 95.0\text{ kN} \cdot 2.85\text{ m} = \mathbf{270.75\text{ kN}\cdot\text{m}}$$
- Direct Tension Steel:
  $$A_{st1} = \frac{P_u}{0.87 f_y} = \frac{580,000}{0.87 \cdot 500} = \frac{580,000}{435} = \mathbf{1333.3\text{ mm}^2}$$
- Flexural Tension Steel ($d_{ch} = 600 - 50 - 10 = 540\text{ mm}$):
  $$A_{st2} = \frac{M_u}{0.87 f_y \cdot (0.9 d_{ch})} = \frac{270.75 \times 10^6}{435 \cdot (0.9 \cdot 540)} = \frac{270.75 \times 10^6}{211,410} = \mathbf{1280.7\text{ mm}^2}$$
- Steel on Tensile Face:
  $$A_{st,face} = \frac{1333.3}{4} + 1280.7 = 333.3 + 1280.7 = 1614.0\text{ mm}^2$$
- Total Chimney Steel (all 4 faces distributed):
  Provide **16 nos. 20 mm dia Fe 500 TMT bars** ($A_{st,provided} = 16 \times 314 = \mathbf{5026\text{ mm}^2}$).
  $$\text{Steel Percentage } p = \frac{5026}{(600)^2} \cdot 100 = \frac{5026}{360,000} \cdot 100 = \mathbf{1.40\%} \ge 0.80\% \quad (\mathbf{SAFE})$$
- Confinement Stirrups: Provide **10 mm dia closed ties @ 125 mm c/c** (Grade Fe 500) with $135^{\circ}$ anti-burst hooks.

#### Step 7: Surface Crack Width Verification per IS 456 Annex F
Under working service load ($P_{service} = T_u / 1.5 = 386.7\text{ kN}, M_{service} = 180.5\text{ kN}\cdot\text{m}$):
- Working tensile stress in steel:
  $$\sigma_s = \frac{386700}{5026} + \frac{180.5 \times 10^6}{(5026 \cdot 0.9 \cdot 540)} = 76.9 + 73.9 = \mathbf{150.8\text{ N/mm}^2}$$
- Strain in rebar:
  $$\epsilon_1 = \frac{\sigma_s}{E_s} = \frac{150.8}{2.0 \times 10^5} = 7.54 \times 10^{-4}$$
- Rebar clear spacing on chimney face:
  $$s_{bar} = \frac{600 - 2(50) - 2(10) - 20}{4 - 1} = \frac{460}{3} = 153.3\text{ mm}$$
- Distance to nearest bar surface ($a_{cr}$):
  $$a_{cr} = \sqrt{\left(\frac{153.3}{2}\right)^2 + (50)^2} - \frac{20}{2} = \sqrt{5875 + 2500} - 10 = \sqrt{8375} - 10 = 91.5 - 10 = \mathbf{81.5\text{ mm}}$$
- Surface Crack Width:
  $$w_{cr} = \frac{3 \cdot a_{cr} \cdot \epsilon_1}{1 + 2 \left(\frac{a_{cr} - c_{min}}{h - x}\right)} = \frac{3 \cdot 81.5 \cdot (7.54 \times 10^{-4})}{1 + 2 \left(\frac{81.5 - 50}{600 - 150}\right)} = \frac{0.1844}{1 + 2(0.070)} = \frac{0.1844}{1.14} = \mathbf{0.162\text{ mm}}$$
- Crack Width Compliance:
  $$w_{cr} = 0.162\text{ mm} \le 0.20\text{ mm} \quad (\mathbf{COMPLIANT \ WITH \ IS \ 456 \ CLAUSE \ 35.3.2})$$

---

## 5. Revision Summary
- Transmission footings operate under dual structural modes: bottom steel resists downward bearing, top steel resists upward frustum uplift.
- Chimneys are short members carrying combined direct axial tension ($T_u$) and lateral shear flexure ($V_u h_c$).
- Two-way punching shear governs pad depth $t_p$; nominal punching stress must satisfy $\tau_v \le 0.25 \sqrt{f_{ck}}$.
- Crack width control ($w_{cr} \le 0.20\text{ mm}$) protects internal steel stubs from groundwater corrosion.
