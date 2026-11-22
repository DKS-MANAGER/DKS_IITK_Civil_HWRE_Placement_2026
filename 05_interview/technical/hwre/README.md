# Hydraulics & Water Resources Engineering (HWRE) Master Interview Guide



This guide establishes the governing theoretical formulations, engineering standards, open-channel flow mechanics, hydrology, and interview problem-solving frameworks for postgraduate placements in HWRE and Core Civil Infrastructure.



---



## 1. Open-Channel Hydraulics & Energy Principles



### A. Specific Energy & Critical Flow

The specific energy $E$ at any channel section is the energy head measured relative to the channel bed:

$$E = y + \frac{V^2}{2g} = y + \frac{Q^2}{2g A^2}$$

For a rectangular channel of width $b$ with unit discharge $q = Q/b$:

$$E = y + \frac{q^2}{2g y^2}$$

At critical flow, specific energy is minimum for a given discharge ($dE/dy = 0$):

$$\frac{dE}{dy} = 1 - \frac{q^2}{g y^3} = 0 \quad \Longrightarrow \quad y_c = \sqrt[3]{\frac{q^2}{g}}$$

- **Critical Velocity:** $V_c = \sqrt{g y_c}$

- **Froude Number:** $Fr = \frac{V}{\sqrt{g D}} = 1$ at critical state ($Fr < 1$ subcritical; $Fr > 1$ supercritical).

- **Minimum Specific Energy:** $E_{min} = \frac{3}{2} y_c$ (rectangular channel).



### B. Hydraulic Jumps & Energy Dissipation

When supercritical flow transitions rapidly to subcritical flow, a hydraulic jump forms.

By equating the momentum function $M = \frac{Q^2}{g A} + A \overline{y}$ across the jump:

$$\frac{y_2}{y_1} = \frac{1}{2} \left( \sqrt{1 + 8 Fr_1^2} - 1 \right) \quad \text{(Belanger Equation)}$$

Energy head loss across the jump:

$$\Delta E = E_1 - E_2 = \frac{(y_2 - y_1)^3}{4 y_1 y_2}$$

- **Jump Classification:** Undular ($1 < Fr_1 < 1.7$), Weak ($1.7 < Fr_1 < 2.5$), Oscillating ($2.5 < Fr_1 < 4.5$), Steady ($4.5 < Fr_1 < 9.0$, dissipation 45-70%), Strong ($Fr_1 > 9.0$) [SRC-OCH01].



### C. Gradually Varied Flow (GVF) & Profile Classification

Governing differential equation of GVF:

$$\frac{dy}{dx} = \frac{S_0 - S_f}{1 - Fr^2}$$

Where $S_0$ is bed slope and $S_f = \frac{n^2 V^2}{R^{4/3}}$ is friction slope from Manning's formula.



**Profile Categories:**

- **Mild Slope ($y_n > y_c$):** $M_1$ ($y > y_n > y_c$, backwater curve upstream of dams), $M_2$ ($y_n > y > y_c$, drawdown curve upstream of free overfall), $M_3$ ($y_n > y_c > y$, jump formation downstream of sluice gate).

- **Steep Slope ($y_c > y_n$):** $S_1$ ($y > y_c > y_n$), $S_2$ ($y_c > y > y_n$, drawdown), $S_3$ ($y_c > y_n > y$).

- **Critical Slope ($y_n = y_c$):** $C_1, C_3$.

- **Horizontal Slope ($S_0 = 0$):** $H_2, H_3$.

- **Adverse Slope ($S_0 < 0$):** $A_2, A_3$.



---



## 2. Engineering Hydrology & River Engineering



### A. Unit Hydrograph (UH) Theory

Sherman's 1-hour/D-hour Unit Hydrograph assumes:

1. **Linear Response:** Runoff ordinates are directly proportional to effective rainfall excess depth ($Q(t) \propto R_{eff}$).

2. **Time Invariance:** The watershed response characteristics are stationary over time.

- **S-Curve Derivation:** Continuous accumulation of staggered unit hydrographs to transition from $D$-hour UH to $D'$-hour UH:

  $$S(t) = \sum UH_D(t - n D)$$



### B. Hydrologic Flood Routing (Muskingum Method)

Relates storage to prism and wedge storage in natural river reaches:

$$S = K [x I + (1-x) Q]$$

The routed outflow equation:

$$Q_{j+1} = C_0 I_{j+1} + C_1 I_j + C_2 Q_j$$

where $C_0 + C_1 + C_2 = 1.0$ and $x \approx 0.1 - 0.3$ for natural rivers.



### C. Bridge Scour & Lacey's Regime Equations

Under **IRC:78-2014**, Lacey's regime scour depth for alluvial beds:

$$d_{sm} = 0.473 \left( \frac{Q}{f} \right)^{1/3}$$

where silt factor $f = 1.76 \sqrt{d_{50}}$ ($d_{50}$ in mm).

- Pier maximum scour: $d_{max} = 2.0 \times d_{sm}$.

- Superstructure submerged deck pressure scour requires secondary contraction and vortex shedding correction [SRC-SED01].



---



## 3. High-Frequency Interview Practice Problems



1. **Problem (Specific Energy & Sluice Gate):** A rectangular channel 4 m wide carries a discharge of $12 \text{ m}^3/\text{s}$ at a depth of 2.0 m. A sluice gate is lowered, creating a contracted vena contracta depth of 0.5 m downstream.

   - *Question:* Find the alternate depth to 0.5 m and the energy loss if a hydraulic jump forms downstream.

   - *Calculation:*

     Unit discharge $q = 12 / 4 = 3.0 \text{ m}^2/\text{s}$.

     Critical depth $y_c = (q^2 / g)^{1/3} = (9 / 9.81)^{1/3} = 0.971 \text{ m}$.

     At $y_1 = 0.5 \text{ m}$ (supercritical, since $y_1 < y_c$):

     $Fr_1 = \frac{V_1}{\sqrt{g y_1}} = \frac{3.0 / 0.5}{\sqrt{9.81 \times 0.5}} = \frac{6.0}{2.215} = 2.71$.

     Conjugate subcritical depth $y_2$:

     $$y_2 = \frac{0.5}{2} \left( \sqrt{1 + 8(2.71)^2} - 1 \right) = 0.25 \times (7.72 - 1) = 1.68 \text{ m}.$$

     Energy dissipation:

     $$\Delta E = \frac{(1.68 - 0.5)^3}{4 \times 0.5 \times 1.68} = \frac{(1.18)^3}{3.36} = \frac{1.643}{3.36} = 0.489 \text{ m}.$$



---



## 4. Traceable Reference Citations



- **[SRC-OCH01]** Chow, Ven Te, *Open-Channel Hydraulics*, McGraw-Hill.

- **[SRC-OCH02]** Subramanya, K., *Flow in Open Channels*, 5th Ed., McGraw-Hill India.

- **[SRC-HYD01]** Subramanya, K., *Engineering Hydrology*, 4th Ed., McGraw-Hill India.

- **[STD-IRC78]** Indian Roads Congress, *IRC:78-2014 Code of Practice for Road Bridges (Foundations and Substructure)*.

