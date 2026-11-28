# Geotechnical Engineering & Dynamic Machine Foundations

> **Module 04: Geotechnical Engineering**  
> **Target Role:** Engineer (Civil / Structural / Industrial Infrastructure)  
> **Key Standards:** IS 2974 (Parts 1-5), IS 1904, IS 2911 (Parts 1-4), IS 6403, IS 1892  
> **Focus:** Machine foundation dynamics, pile foundation design, soil-structure interaction, and settlement

---

## 1. Machine Foundation Dynamics (IS 2974)

In chemical and hydrocarbon processing plants, rotating and reciprocating machinery (pumps, compressors, gas turbines, centrifuges) generate periodic unbalanced forces that transmit vibrations to the supporting soil mass.

```
       ┌─────────────────────────────────────────────────┐
       │     Rotating / Reciprocating Machine (Mass Mm)  │
       └────────────────────────┬────────────────────────┘
                                │ Anchor Bolts
       ┌────────────────────────┴────────────────────────┐
       │     Massive Concrete Foundation Block (Mass Mb) │
       └────────────────────────┬────────────────────────┘
                                │ Dynamic Soil Contact
       ~~~~~~~~~~~~~~~~~~~~~~~~~▼~~~~~~~~~~~~~~~~~~~~~~~~~
            Equivalent Soil Spring (Kz) & Dashpot (Cz)
```

### A. Dynamic Design Criteria (IS 2974 Part 1 & Part 3):
1. **Resonance Avoidance (Frequency Tuning):**
   - Natural frequency of foundation-soil system ($f_n$) must be well separated from operating frequency ($f_o$):
     $$\frac{f_n}{f_o} < 0.8 \quad \text{(Low-tuned foundation)} \quad \text{OR} \quad \frac{f_n}{f_o} > 1.25 \quad \text{(High-tuned foundation)}$$
   - High-speed machinery (e.g., 3000 RPM / 50 Hz centrifugal turbines): Usually low-tuned ($f_n \approx 15 - 25\text{ Hz}$).
   - Low-speed machinery (e.g., 300-600 RPM reciprocating compressors): Usually high-tuned on rigid block foundations ($f_n > 15\text{ Hz}$).
2. **Mass Ratio Requirement:**
   - For rotary machines: Foundation mass $M_b \ge 3 \times M_m$.
   - For reciprocating machines: Foundation mass $M_b \ge 5 \times M_m$.
3. **Amplitude Limits:**
   - Maximum permissible vertical and horizontal vibration amplitude under operating conditions:
     $$A_{peak-to-peak} \le 0.02 - 0.05\text{ mm} \quad (20 - 50\text{ microns})$$
   - For sensitive high-precision turbomachinery, vendor criteria frequently dictate $A \le 15\text{ microns}$.
4. **Soil Bearing Pressure Under Dynamic Conditions:**
   - Static soil pressure plus dynamic pressure must not exceed $75\%$ to $80\%$ of allowable bearing capacity to prevent dynamic shakedown and settlement:
     $$q_{stat} + q_{dyn} \le 0.80 \cdot q_{allow}$$
   - No uplift (separation between foundation base and soil) permitted under any operating condition: $q_{min} \ge 0$.

---

## 2. Dynamic Soil Parameters & Elastic Half-Space Theory

To calculate the natural frequency, the soil is represented by equivalent dynamic spring constants:
- **Coefficient of Elastic Uniform Compression ($C_u$):**
  $$C_u = \frac{E_s}{1 - \mu^2} \frac{1}{\sqrt{A}}$$
  where $E_s$ is dynamic soil modulus ($E_s = 2 G_s (1 + \mu)$), $G_s$ is dynamic shear modulus, $\mu$ is Poisson's ratio, and $A$ is base contact area.
- **Vertical Soil Spring Stiffness ($K_z$):**
  $$K_z = C_u \cdot A$$
- **Natural Frequency in Vertical Vibration ($f_{nz}$):**
  $$\omega_{nz} = \sqrt{\frac{K_z}{m_{total}}} \quad (\text{rad/s}), \quad f_{nz} = \frac{\omega_{nz}}{2\pi} \quad (\text{Hz})$$
  where $m_{total} = M_{foundation} + M_{machine} + M_{participating\_soil}$.

---

## 3. Deep Foundations & Pile Capacity (IS 2911:2010)

Where shallow soils exhibit low bearing capacity ($q_{allow} < 100\text{ kN/m}^2$) or high compressibility (e.g., coastal mudflats at Jamnagar, Lekki Nigeria, or Visakhapatnam), heavy static and dynamic equipment must be supported on pile groups:

### A. Ultimate Pile Axial Capacity ($Q_u$):
$$Q_u = Q_b + Q_s = q_b A_b + \sum f_s A_s$$
- **Bored Cast-in-Situ Piles in Granular Soil (IS 2911 Part 1/Sec 2):**
  $$Q_u = A_b (\sigma_{vb}' N_q) + \sum K \sigma_{vi}' \tan\delta \cdot A_{si}$$
  where $\sigma_{vb}'$ is effective overburden pressure at pile tip (capped at critical depth $15-20 D$), $N_q$ is bearing capacity factor, $K$ is earth pressure coefficient, and $\delta$ is pile-soil friction angle ($\delta \approx \phi$).
- **Bored Piles in Cohesive Soil:**
  $$Q_u = 9 c_b A_b + \sum \alpha c_i A_{si}$$
  where $\alpha$ is adhesion factor ($\alpha \approx 0.3 - 0.5$ for stiff-to-hard clays).

### B. Safe Pile Working Load ($Q_{safe}$):
$$Q_{safe} = \frac{Q_u}{FOS} \quad (\text{where } FOS = 2.50 \text{ per IS 2911})$$
Subject to mandatory confirmation by initial and routine vertical, lateral, and cyclic pile load tests.

---

## 4. Worked Numerical: Dynamic Machine Foundation Analysis

### Problem Statement:
A centrifugal compressor weighing $W_m = 80\text{ kN}$ operating at $N = 3000\text{ RPM}$ ($f_o = 50\text{ Hz}$) is to be supported on a rectangular concrete block foundation. 
- Soil investigation: Dense sandy gravel, dynamic shear modulus $G_s = 40\text{ MPa}$, Poisson's ratio $\mu = 0.30$, unit weight $\gamma = 18.5\text{ kN/m}^3$.
- Safe bearing capacity $q_{allow} = 220\text{ kN/m}^2$.
- Preliminary foundation dimensions: Length $L = 4.0\text{ m}$, Width $B = 3.0\text{ m}$, Height $H = 1.5\text{ m}$.
- Density of reinforced concrete $\gamma_c = 25\text{ kN/m}^3$.
Verify the mass ratio, natural frequency, tuning condition, and static bearing pressure.

### A. Step 1: Mass & Mass Ratio Check
- Volume of concrete block: $V = 4.0 \times 3.0 \times 1.5 = 18.0\text{ m}^3$.
- Weight of foundation block: $W_f = 18.0 \times 25.0 = 450.0\text{ kN}$.
- Mass of foundation $M_f = \frac{450 \times 10^3}{9.81} = 45,871\text{ kg} = 45.87\text{ tonnes}$.
- Mass of machine $M_m = \frac{80 \times 10^3}{9.81} = 8,155\text{ kg} = 8.15\text{ tonnes}$.
- **Mass Ratio:**
  $$\frac{M_f}{M_m} = \frac{45.87}{8.15} = 5.63 \ge 3.0 \quad \text{[SATISFIED PER IS 2974]}$$

### B. Step 2: Static Bearing Pressure Check
- Total vertical load $W_{total} = W_f + W_m = 450 + 80 = 530.0\text{ kN}$.
- Base contact area $A = L \times B = 4.0 \times 3.0 = 12.0\text{ m}^2$.
- Static bearing pressure:
  $$q_{actual} = \frac{530.0}{12.0} = 44.17\text{ kN/m}^2$$
- Factor of safety against allowable bearing capacity:
  $$\frac{q_{allow}}{q_{actual}} = \frac{220}{44.17} = 4.98 \gg 2.5 \quad \text{[HIGHLY CONSERVATIVE, SAFE]}$$

### C. Step 3: Dynamic Soil Spring Stiffness ($K_z$)
For a rectangular surface footing, equivalent circular radius:
$$r_o = \sqrt{\frac{L \cdot B}{\pi}} = \sqrt{\frac{12.0}{\pi}} = 1.954\text{ m}$$
Dynamic vertical stiffness from elastic half-space theory:
$$K_z = \frac{4 G_s r_o}{1 - \mu} = \frac{4 \times (40 \times 10^6) \times 1.954}{1 - 0.30} = 4.466 \times 10^8\text{ N/m} = 446.6\text{ MN/m}$$

### D. Step 4: Natural Frequency & Tuning Verification
- Total oscillating mass (including $20\%$ participating soil mass estimate):
  $$M_{soil} \approx 0.20 \times (M_f + M_m) = 0.20 \times (45.87 + 8.15) = 10.80\text{ tonnes}$$
  $$M_{eff} = 45.87 + 8.15 + 10.80 = 64.82\text{ tonnes} = 64,820\text{ kg}$$
- Circular natural frequency:
  $$\omega_{nz} = \sqrt{\frac{K_z}{M_{eff}}} = \sqrt{\frac{4.466 \times 10^8}{64,820}} = 82.99\text{ rad/s}$$
- Natural frequency in Hz:
  $$f_{nz} = \frac{\omega_{nz}}{2\pi} = \frac{82.99}{2 \times 3.14159} = 13.21\text{ Hz}$$
- Operating frequency of compressor:
  $$f_o = \frac{3000}{60} = 50.0\text{ Hz}$$
- **Frequency Ratio:**
  $$\frac{f_{nz}}{f_o} = \frac{13.21}{50.0} = 0.264$$
- **Tuning Evaluation:**
  Since $\frac{f_{nz}}{f_o} = 0.264 < 0.80$, the foundation is **Low-Tuned**.
  The frequency ratio is safely outside the resonance exclusion zone ($0.80 - 1.25$). During machine startup and shutdown, the compressor will briefly pass through resonance at $13.2\text{ Hz}$ in a few seconds, which is safely absorbed by internal soil material damping ($\xi \approx 5-10\%$).
