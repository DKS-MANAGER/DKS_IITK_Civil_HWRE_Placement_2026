# ENGINEERS INDIA LIMITED (EIL): TECHNICAL INTERVIEW QUESTION MASTER BANK

Every technical question in this master bank is classified into one of four verified evidence tiers:
- `[Reported Actual Question]`: Confirmed reported from past EIL campus recruitment interviews (including IndiaBIX reports and 2024 campus placement transcripts).
- `[Repeated Across Experiences]`: Recurring technical pattern observed across EIL, IOCL, and BPCL Civil/Project Engineer technical panels.
- `[Similar-Company Practice Question]`: Typical PSU / Energy EPC core interview question (ONGC, GAIL, HPCL).
- `[Newly Generated Practice Question]`: Rigorous problem crafted specifically for M.Tech Civil (HWRE) candidates facing EIL's heavy industrial and cooling water infrastructure panels.

---

## 1. Fluid Machinery, Pumps, NPSH & Affinity Laws (Core EIL Refinery Utility Tests)

### Question 1 `[Reported Actual Question]`
**Interviewer**: *"In a refinery cooling water circuit, what is the difference between NPSHA and NPSHR? What happens if NPSHA drops below NPSHR, and how do you calculate the available suction head in an open cooling tower basin?"*

**Technical Depth & Mathematical Formulation**:
- **NPSHA (Net Positive Suction Head Available)**: Absolute fluid head at the pump suction nozzle above vapor pressure of the liquid, determined solely by piping geometry and ambient conditions:
  $$\text{NPSHA} = \frac{P_{\text{surface}} - P_v}{\rho g} + z_{\text{liquid}} - h_f$$
  Where:
  - $P_{\text{surface}}$ = Atmospheric or vessel surface pressure ($\text{Pa}$).
  - $P_v$ = Saturation vapor pressure of the liquid at operating temperature ($\text{Pa}$).
  - $z_{\text{liquid}}$ = Static elevation of liquid surface above pump impeller centerline ($+z$ for flooded suction, $-z$ for suction lift).
  - $h_f$ = Total frictional and minor head losses in the suction piping ($\text{m}$).
- **NPSHR (Net Positive Suction Head Required)**: Minimum suction head required at the eye of the impeller to prevent the local static pressure from falling below vapor pressure, determined empirically by the pump manufacturer (usually defined at $3\%$ head drop, NPSH3).
- **Cavitation Physics**: When $\text{NPSHA} < \text{NPSHR}$, local static pressure at the blade inlet drops below $P_v$. Liquid instantaneously boils, creating micro-vapor bubbles. As these bubbles travel into higher pressure zones of the impeller, they violently implode ($P_{\text{collapse}} > 1,000\text{ MPa}$, micro-jets up to $1,000\text{ m/s}$), pitting impeller metal, generating high-frequency acoustic noise ("pumping gravel"), and destroying mechanical shaft seals.
- **Cooling Tower Basin Calculation**:
  For an open basin at atmospheric pressure ($P_{\text{atm}} = 101.3\text{ kPa}$), water at $35^\circ\text{C}$ ($P_v = 5.62\text{ kPa}$), static water level $z = +2.5\text{ m}$ above pump centerline, suction head loss $h_f = 0.8\text{ m}$:
  $$\frac{P_{\text{atm}} - P_v}{\rho g} = \frac{101,300 - 5,620}{994 \times 9.81} = \frac{95,680}{9,751} = 9.81\text{ m}$$
  $$\text{NPSHA} = 9.81 + 2.5 - 0.8 = 11.51\text{ meters}$$
  *EIL Rule of Thumb*: Maintain a safety margin $\text{NPSHA} \ge \text{NPSHR} + 0.6\text{ m}$ (or $\text{NPSHA} \ge 1.2 \times \text{NPSHR}$).

---

### Question 2 `[Reported Actual Question]`
**Interviewer**: *"State the Pump Affinity Laws. If a cooling water pump running at 1450 RPM delivering 500 m³/hr at 40 m head is throttled by changing the impeller diameter or speed to 1200 RPM, how do flow, head, and power change?"*

**Mathematical Formulation & Solution**:
For a geometrically similar centrifugal pump with constant impeller diameter ($D_1 = D_2$) operating at speeds $N_1$ and $N_2$:
$$\text{Flow Rate: } \frac{Q_1}{Q_2} = \frac{N_1}{N_2}$$
$$\text{Head: } \frac{H_1}{H_2} = \left(\frac{N_1}{N_2}\right)^2$$
$$\text{Brake Power: } \frac{P_1}{P_2} = \left(\frac{N_1}{N_2}\right)^3$$

**Calculations for $N_1 = 1450\text{ RPM} \rightarrow N_2 = 1200\text{ RPM}$**:
- Speed Ratio: $\frac{N_2}{N_1} = \frac{1200}{1450} = 0.8276$
- New Flow Rate:
  $$Q_2 = Q_1 \times 0.8276 = 500 \times 0.8276 = 413.8\text{ m}^3/\text{hr}$$
- New Head:
  $$H_2 = H_1 \times (0.8276)^2 = 40 \times 0.6849 = 27.4\text{ meters}$$
- Power Ratio:
  $$\frac{P_2}{P_1} = (0.8276)^3 = 0.5668 \quad (43.32\%\text{ energy reduction})$$
*Practical EIL Consultant Context*: Speed reduction via Variable Frequency Drives (VFD) saves significantly more energy than discharge valve throttling, because power scales with the cube of speed.

---

### Question 3 `[Reported Actual Question]`
**Interviewer**: *"What is a temperature cross in shell-and-tube heat exchangers, and why is it impossible in a single-shell pass counter-flow heat exchanger?"*

**Technical Depth**:
- **Temperature Cross Definition**: A condition where the outlet temperature of the cold fluid ($T_{c,\text{out}}$) exceeds the outlet temperature of the hot fluid ($T_{h,\text{out}}$).
- **Thermodynamic Possibility**:
  - In a **pure counter-current single-pass exchanger**, a temperature cross is completely feasible and thermodynamically valid because the hot fluid enters where the cold fluid exits, maintaining a positive local temperature difference ($\Delta T = T_h - T_c > 0$) along the entire length.
  - In a **parallel-flow (co-current) exchanger**, a temperature cross is strictly impossible because the fluids exit at the same end; as soon as their temperatures equalize, heat transfer ceases ($\Delta T \rightarrow 0$), violating the Second Law of Thermodynamics if cold exceeds hot.
  - In **multipass shell-and-tube exchangers (1 shell pass, 2 tube passes)**, an apparent temperature cross causes the Log Mean Temperature Difference (LMTD) correction factor ($F$) to drop sharply below $0.80$, leading to severe thermal inefficiencies and temperature reversal in the co-current pass.
- *EIL Solution*: When process heat integration requires cold outlet higher than hot outlet, EIL specifies **multiple shell passes in series (e.g., 2 shell passes or two 1-2 exchangers in series)** to maintain $F \ge 0.85$.

---

## 2. Industrial Structural & Geotechnical Engineering (Pipe Racks, Foundations & Machine Bases)

### Question 4 `[Repeated Across Experiences]`
**Interviewer**: *"In a refinery pipe rack supporting 30 process lines and heavy cable trays, what load combinations do you consider, and how do you design the intermediate longitudinal anchor bays?"*

**Detailed Structural Methodology**:
- **Pipe Rack Loads (per IS 875, IS 800:2007, and OISD-STD-118)**:
  1. *Dead Load ($DL$)*: Weight of steel structural members, fireproofing concrete casing (typically $50\text{ mm}$ thick up to first tier), cable trays, and walkways.
  2. *Operating Pipe Load ($PL_{\text{op}}$)*: Weight of pipe steel, thermal insulation (calcium silicate/mineral wool), and process liquid (or water fill during hydrostatic testing). Typical design allowance: $1.0\text{ to }1.5\text{ kPa}$ per pipe tier for small-bore pipes, or actual modeled loads for lines $\ge 12''$.
  3. *Thermal Friction Load ($F_{\text{friction}}$)*: Sliding friction between steel pipe and transverse support beams as pipes expand/contract:
     $$F_{\text{friction}} = \mu \times W_{\text{operating}}$$
     Where $\mu = 0.30$ (steel-on-steel) or $0.10$ (PTFE sliding plates).
  4. *Thermal Anchor Load ($F_{\text{anchor}}$)*: Massive horizontal reaction transmitted into the anchor bay where expansion loops terminate.
  5. *Wind Load ($WL$) & Earthquake Load ($EQ$)*: Transverse wind on pipes (shielding factor considered per IS 875 Part 3); seismic zone loading per IS 1893 Part 4.
- **Anchor Bay Function & Design**:
  - Longitudinal expansion loops are anchored at a dedicated bay (typically every $60\text{ to }100\text{ m}$).
  - The anchor bay is braced vertically using heavy diagonal chevron or X-bracing in the longitudinal plane.
  - Horizontal pipe rack plan bracing transmits all cumulative thermal thrust loads from intermediate bays directly to the braced anchor bay columns, preventing progressive longitudinal frame displacement.

---

### Question 5 `[Repeated Across Experiences]`
**Interviewer**: *"How do you design a block foundation for a heavy reciprocating compressor running at 450 RPM in a petrochemical plant per IS 2974?"*

**Geotechnical & Dynamic Foundation Physics**:
- **Resonance Avoidance**: Operating frequency $f_0 = \frac{450}{60} = 7.5\text{ Hz}$.
  The foundation-soil system natural frequency in vertical, sliding, and rocking modes ($f_n$) must avoid resonance:
  $$\text{Under-tuned (Low-tuned): } f_n \le 0.80 f_0 \quad (f_n \le 6.0\text{ Hz})$$
  $$\text{Over-tuned (High-tuned): } f_n \ge 1.25 f_0 \quad (f_n \ge 9.38\text{ Hz})$$
- **Foundation Mass Criteria**:
  $$M_{\text{concrete block}} \ge 5.0 \times M_{\text{reciprocating compressor}}$$
  The center of gravity of the combined machine-plus-foundation system should lie in the same vertical line as the centroid of the foundation base contact area (eccentricity $e \le 5\%$ of base width to prevent rocking coupling).
- **Settlement & Permissible Amplitude**: Maximum dynamic vibration amplitude must not exceed $0.05\text{ mm}$ ($50\text{ }\mu\text{m}$) at operating speed to safeguard bearings and connected piping flanges.

---

## 3. OISD Standards, Refinery Drainage & Storage Tank Farm Layouts

### Question 6 `[Reported Actual Question]`
**Interviewer**: *"Explain the statutory requirements of OISD-STD-118 and OISD-STD-244 for crude oil storage tank farm layouts, dyke enclosures, and containment volumes."*

**Statutory Safety Formulation**:
- **Dyke Enclosure Capacity (OISD-STD-118)**:
  - The net containment capacity of a bunded dyke area enclosing multiple storage tanks must be equal to the capacity of the **largest single tank** situated within the dyked area.
  - Dyke wall height: Minimum $1.0\text{ m}$, maximum $2.0\text{ m}$ from inside finished ground level (to permit natural ventilation and emergency firefighting egress).
- **Separation Distances**:
  - Distance between floating roof tanks containing Class A/B hydrocarbons: Minimum $D/2$ (where $D$ is the diameter of the larger tank) or $15\text{ m}$, whichever is greater.
  - Distance from tank shell to dyke wall: Minimum $D/2$.
- **Oily Water Sewer (OWS) vs Storm Water Drain (SWD)**:
  - Process areas and dyked enclosures feature dedicated segregated drainage.
  - Normal rainwater is routed via bypass valves to SWD. Upon detection of oil contamination or during plant washdown, dyke valves route contaminated effluent directly into the **Oily Water Sewer (OWS)** leading to the Effluent Treatment Plant (ETP) Corrugated Plate Interceptor (CPI) / Dissolved Air Flotation (DAF) units.
