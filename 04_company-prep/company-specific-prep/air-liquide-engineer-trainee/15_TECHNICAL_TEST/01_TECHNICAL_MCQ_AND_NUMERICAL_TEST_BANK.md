# TECHNICAL TEST: PRACTICE QUESTION BANK & NUMERICAL PROBLEMS

## Section 1: Cryogenic Thermodynamics & Fluid Mechanics MCQs

### Question 1 `[Reported Actual Question]`
What is the primary thermodynamic mechanism utilized in cryogenic air separation units to achieve refrigeration and liquefaction of air below its inversion temperature?
- (A) Rankine Cycle Condensation
- (B) Isentropic Expansion in Cryogenic Turbo-Expanders & Joule-Thomson Expansion
- (C) Vapor Compression Refrigeration using R-134a
- (D) Stirling Heat Pump Absorption
**Answer**: **(B)**
**Explanation**: Air has a maximum Joule-Thomson inversion temperature of $\approx 600\text{ K} (+327^\circ\text{C})$. At ambient temperatures, throttling through a JT valve cools the gas, but modern ASUs achieve high thermodynamic efficiency by using cryogenic turbo-expanders that extract work isentropically ($\Delta h = W_{\text{turbine}}$), generating the deep cold required for air liquefaction.

---

### Question 2 `[Similar-Company Practice Question]`
Why are austenitic stainless steels (such as ASTM A312 TP304L) selected for cryogenic piping conveying liquid nitrogen at $-196^\circ\text{C}$, whereas ferritic carbon steels are strictly prohibited?
- (A) Austenitic steels have significantly lower thermal conductivity than carbon steel.
- (B) Austenitic steels possess a Face-Centered Cubic (FCC) crystal structure which exhibits no ductile-to-brittle transition temperature (DBTT).
- (C) Carbon steel dissolves in liquid nitrogen under pressure.
- (D) Austenitic steels have a lower coefficient of thermal expansion than carbon steel.
**Answer**: **(B)**
**Explanation**: Body-Centered Cubic (BCC) metals like carbon steel experience a sharp drop in impact toughness at sub-zero temperatures (DBTT), failing catastrophically via brittle cleavage fracture. Face-Centered Cubic (FCC) austenitic stainless steels retain high dislocation mobility, high ductility, and Charpy notch toughness ($>50\text{ J}$) down to cryogenic temperatures ($4\text{ K}$).

---

## Section 2: Worked Civil & Fluid Numerical Problem

### Numerical Problem: Pipe Sizing & Pressure Drop in Liquid Oxygen Line
**Problem Statement**:
A liquid oxygen ($LOX$) transfer line carries a mass flow rate $\dot{m} = 12.0\text{ kg/s}$ from a bulk storage tank to a pump suction header.
- Liquid density: $\rho = 1,140\text{ kg/m}^3$.
- Dynamic viscosity: $\mu = 1.9 \times 10^{-4}\text{ Pa}\cdot\text{s}$.
- Pipe material: Stainless Steel ASTM A312 TP304L, internal diameter $D = 80\text{ mm} = 0.080\text{ m}$.
- Pipe equivalent length (including elbows and valves): $L_{\text{eq}} = 45.0\text{ m}$.
- Pipe roughness: $\epsilon = 0.015\text{ mm} = 1.5 \times 10^{-5}\text{ m}$.

**Calculate**:
1. Flow velocity ($v$).
2. Reynolds number ($Re$).
3. Darcy friction factor ($f$) and frictional pressure drop ($\Delta P_f$).

**Step-by-Step Solution**:
1. *Cross-Sectional Area of Pipe*:
   $$A = \frac{\pi}{4} D^2 = \frac{\pi}{4} (0.080)^2 = 5.027 \times 10^{-3}\text{ m}^2$$
2. *Flow Velocity*:
   $$v = \frac{\dot{m}}{\rho \times A} = \frac{12.0}{1,140 \times 5.027 \times 10^{-3}} = \frac{12.0}{5.73} = 2.094\text{ m/s}$$
   *(Note: This is well within the recommended velocity limit of $<2.5\text{ m/s}$ to avoid electrostatic charge generation in liquid oxygen service).*
3. *Reynolds Number*:
   $$Re = \frac{\rho \times v \times D}{\mu} = \frac{1,140 \times 2.094 \times 0.080}{1.9 \times 10^{-4}} = \frac{191.0}{1.9 \times 10^{-4}} \approx 1,005,000 \quad (1.0 \times 10^6)$$
   *Flow regime is fully turbulent*.
4. *Relative Roughness & Friction Factor*:
   $$\frac{\epsilon}{D} = \frac{1.5 \times 10^{-5}}{0.080} = 0.0001875$$
   Using Swamee-Jain formula:
   $$\frac{1}{\sqrt{f}} = -2 \log_{10} \left( \frac{\epsilon / D}{3.7} + \frac{5.74}{Re^{0.9}} \right)$$
   $$\frac{1}{\sqrt{f}} = -2 \log_{10} \left( \frac{0.0001875}{3.7} + \frac{5.74}{(1.0 \times 10^6)^{0.9}} \right) = -2 \log_{10} (5.068 \times 10^{-5} + 2.285 \times 10^{-5}) \approx 8.27$$
   $$f \approx (1 / 8.27)^2 \approx 0.0146$$
5. *Frictional Pressure Drop (Darcy-Weisbach Equation)*:
   $$\Delta P_f = f \times \frac{L_{\text{eq}}}{D} \times \frac{\rho v^2}{2} = 0.0146 \times \left(\frac{45.0}{0.080}\right) \times \left(\frac{1,140 \times (2.094)^2}{2}\right)$$
   $$\Delta P_f = 0.0146 \times 562.5 \times (570 \times 4.385) = 8.2125 \times 2499.5 = 20,527\text{ Pa} \approx 0.205\text{ bar}$$
   *Engineering Interpretation*: A pressure loss of $0.205\text{ bar}$ must be accounted for to ensure Net Positive Suction Head Available ($NPSHA$) exceeds the cryogenic pump's $NPSHR$ by at least $0.5\text{ bar}$ to prevent liquid flashing and cavitation.
