# Core Civil Engineering Technical Interview Master Guide

This guide establishes the fundamental governing principles, Indian Standard design codes (IS 456, IS 800), structural mechanics, and geotechnical engineering foundations for placement interviews across construction, consulting, and infrastructure organizations.

---

## 1. Mechanics of Materials & Structural Analysis

### A. Shear Force and Bending Moment Relationships
From differential equilibrium of a beam element:
$$\frac{dV}{dx} = -w(x), \quad \frac{dM}{dx} = V(x) \quad \Longrightarrow \quad \frac{d^2M}{dx^2} = -w(x)$$
- Maximum bending moment occurs where shear force changes sign ($V = 0$).
- Points of contraflexure occur where bending moment changes sign ($M = 0$).

### B. Flexure & Shear Stress Distribution
- **Bending Stress (Euler-Bernoulli):**
  $$\frac{\sigma}{y} = \frac{M}{I} = \frac{E}{R}$$
- **Horizontal Shear Stress:**
  $$\tau = \frac{V Q}{I b}$$
  For a rectangular beam ($b \times d$), maximum shear stress occurs at neutral axis: $\tau_{max} = 1.5 \tau_{avg}$.
  For a circular cross section, $\tau_{max} = \frac{4}{3} \tau_{avg}$.
  For an I-section, the web carries $>85\%$ of shear force, while flanges resist $>80\%$ of bending moment.

### C. Mohr's Circle & Principal Stresses
$$\sigma_{1,2} = \frac{\sigma_x + \sigma_y}{2} \pm \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}$$
$$\tau_{max} = \frac{\sigma_1 - \sigma_2}{2}$$

### D. Euler Buckling of Columns
Critical buckling load:
$$P_{cr} = \frac{\pi^2 E I}{(K L)^2}$$
- Both ends pinned: $K = 1.0, L_e = L$
- Both ends fixed: $K = 0.5, L_e = 0.5 L$
- One end fixed, other pinned: $K = 0.707, L_e \approx 0.7 L$
- One end fixed, other free: $K = 2.0, L_e = 2.0 L$

---

## 2. Reinforced Concrete Design (IS 456: 2000)

### A. Limit State of Collapse - Flexure Assumptions (Clause 38)
1. Plane sections normal to the axis remain plane after bending (Bernoulli's hypothesis).
2. Maximum compressive strain in concrete at outermost compression fibre is $0.0035$.
3. Tensile strength of concrete is ignored.
4. Concrete compressive stress block: parabolic up to strain $0.002$, constant rectangular ($0.45 f_{ck}$) up to $0.0035$.
   - Mean compressive stress factor: $0.36 f_{ck}$.
   - Depth of compressive resultant from top fibre: $0.42 x_u$.
5. Minimum tensile strain in reinforcement at failure:
   $$\epsilon_s \ge \frac{0.87 f_y}{E_s} + 0.002$$

### B. Limiting Neutral Axis Depth & Moment of Resistance
$$x_{u,max} / d = 0.53 \text{ (Fe 250)}, \quad 0.48 \text{ (Fe 415)}, \quad 0.46 \text{ (Fe 500)}$$
Limiting moment capacity:
$$M_{u,lim} = 0.36 f_{ck} b x_{u,max} (d - 0.42 x_{u,max})$$
For Fe 415: $M_{u,lim} = 0.138 f_{ck} b d^2$.

---

## 3. Geotechnical Engineering & Soil Mechanics

### A. Weight-Volume Relationships
- **Void Ratio:** $e = V_v / V_s$
- **Porosity:** $n = V_v / V = \frac{e}{1+e}$
- **Phase Equation:** $S e = w G_s$
- **Critical Hydraulic Gradient (Quick-sand condition):**
  $$i_c = \frac{G_s - 1}{1 + e} \approx 1.0 \quad (\text{for typical sands})$$

### B. Effective Stress & Consolidation
Terzaghi's 1D Effective Stress Principle:
$$\sigma' = \sigma - u$$
1D Consolidation Settlement for normally consolidated clay:
$$\Delta H = \frac{C_c H_0}{1 + e_0} \log_{10} \left( \frac{\sigma'_0 + \Delta \sigma'}{\sigma'_0} \right)$$

### C. Shear Strength (Mohr-Coulomb Failure Criterion)
$$\tau_f = c' + \sigma' \tan \phi'$$
- Purely cohesive undrained clay ($\phi_u = 0$): $\tau_f = c_u = q_u / 2$.
- Clean cohesionless dry sand ($c = 0$): $\tau_f = \sigma' \tan \phi'$.

---

## 4. Traceable Reference Standards

- **[STD-IS456]** Bureau of Indian Standards, *IS 456: 2000 Plain and Reinforced Concrete - Code of Practice*.
- **[SRC-IS800]** Bureau of Indian Standards, *IS 800: 2007 General Construction in Steel - Code of Practice*.
- **[SRC-STR01]** Gere, J. M., and Goodno, B. J., *Mechanics of Materials*, 8th Ed., Cengage.
- **[SRC-GEO01]** Das, B. M., and Sobhan, K., *Principles of Geotechnical Engineering*, 9th Ed., Cengage.
