# Practical Engineering Case: High-Pressure Die Casting (HPDC) Defect Investigation

> **Classification:** `[HYPOTHETICAL ENGINEERING CASE - SYNTHETIC DATA]`  
> **Role Alignment:** Ola Electric GET - Advanced Manufacturing (Foundry, Tooling & Die-Casting)  
> **Component:** Aluminum Motor Reduction Gearbox Housing (ADC12 / A383 Alloy)  
> **Defect Focus:** Through-wall gas and shrinkage porosity causing pneumatic leak-test failure (8.5% scrap rate).

---

## 1. Problem Statement & Engineering Context
During End-of-Line (EOL) pneumatic pressure-decay leak testing at $2.0	ext{ bar}$ air pressure, **8.5% of high-pressure die-cast aluminum motor gearbox housings** fail the leak criterion (leak rate $> 1.5	ext{ sccm}$), resulting in a weekly scrap loss exceeding **Rs. 12 Lakhs**. 

The gearbox housing encloses high-speed helical reduction gears and oil bath lubrication. Any through-wall porosity network breaches hermetic sealing, causing transmission oil leaks on customer vehicles. The GET Advanced Manufacturing taskforce must conduct metallurgical defect diagnostics, differentiate gas entrapment from solidification shrinkage, optimize shot-sleeve plunger kinematics, and eliminate leak-test rejections.

---

## 2. Governing Equations & Theoretical Mechanics

### A. Plunger Kinematics & Wave Formation in Shot Sleeve
To avoid air entrapment in horizontal cold-chamber die casting, the slow-shot plunger velocity $v_1$ must match the natural wave speed of molten aluminum inside the sleeve:
$$v_{	ext{critical}} = \sqrt{\frac{g \cdot h (1 - f)^2}{f}}$$
where:
- $g$: Acceleration due to gravity ($9.81\text{ m/s}^2$).
- $h$: Diameter of the shot sleeve ($80\text{ mm} = 0.08\text{ m}$).
- $f$: Sleeve filling ratio ($f = V_{\text{shot}} / V_{\text{sleeve}}$).
- *Laminar Advance Condition:* When $v_1 \approx 0.18\text{--}0.25\text{ m/s}$, molten aluminum forms a smooth solitary planar wave without rolling over and trapping air pockets.

### B. Gate Velocity & Atomization (PQ² Diagram)
Molten metal must enter the die cavity with sufficient velocity to fill thin walls before freezing, governed by the Bernoulli-Torricelli relation:
$$v_{\text{gate}} = C_d \sqrt{\frac{2 P_{\text{metal}}}{\rho_{\text{liquid}}}}$$
- For ADC12 alloy ($\rho = 2,450\text{ kg/m}^3$), at metal pressure $P_{\text{metal}} = 65\text{ MPa}$ and discharge coefficient $C_d = 0.65$:
  $$v_{\text{gate}} = 0.65 \times \sqrt{\frac{2 \times 65 \times 10^6}{2,450}} \approx 47.5\text{ m/s}$$
- *Design Target:* Maintain $v_{\text{gate}}$ between $40\text{ and } 55\text{ m/s}$ to ensure atomized planar spray filling.

### C. Chvorinov's Rule for Shrinkage Solidification
The solidification time $t_s$ of any cast geometric section is proportional to its volume-to-surface-area modulus:
$$t_s = B \cdot \left(\frac{V}{A}\right)^n$$
- $B$: Mold thermal mold constant; $n \approx 2.0$.
- *Directional Solidification Criterion:* Solidification must progress from the thinnest wall sections toward heavy bearing bosses and ultimately into the pressurized biscuit/runners:
  $$\left(\frac{V}{A}\right)_{\text{wall}} < \left(\frac{V}{A}\right)_{\text{boss}} < \left(\frac{V}{A}\right)_{\text{overflow/gate}}$$

### D. Sieverts' Law for Dissolved Hydrogen Gas Porosity
The solubility of diatomic hydrogen gas in molten aluminum obeys Sieverts' law:
$$S_H = K_H \cdot \sqrt{P_{H_2}} \cdot 10^{-\frac{A}{T}}$$
Upon phase transformation from liquid to solid, hydrogen solubility collapses from $0.65\text{ cm}^3/100\text{g}$ to $< 0.03\text{ cm}^3/100\text{g}$. The expelled hydrogen nucleates spherical gas micropores if degassing is incomplete.

---

## 3. Assumptions, Boundary Conditions & Synthetic Data Disclaimer
- **Die-Casting Machine:** 1,200-ton horizontal cold chamber HPDC press.
- **Alloy:** ADC12 (Al-Si10-Cu2-Fe), Liquidus $580^\circ\text{C}$, Solidus $515^\circ\text{C}$, Pouring Temperature $660^\circ\text{C}$.
- **Baseline Parameters:** Sleeve fill ratio $f = 38\%$, Slow-shot speed $v_1 = 0.42\text{ m/s}$, Fast-shot speed $v_2 = 3.8\text{ m/s}$, Intensification pressure $P_3 = 600\text{ bar}$, Vacuum assist: None.
- *Disclaimer: All process parameters, scrap percentages, and metallographic metrics are synthetic simulation values created for placement preparation.*

---

## 4. Engineering Calculations & Quantitative Parametric Studies

```text
Baseline Process Audit:
- Shot Sleeve Diameter: D = 80 mm; Sleeve Length L = 450 mm.
  Total Sleeve Volume: V_sleeve = (pi * 0.04^2) * 0.45 = 2.262 * 10^-3 m^3 = 2,262 cm^3.
- Cast Part Weight (including runners): 2.15 kg.
  Liquid Volume: V_shot = 2.15 / 2.45 * 10^-3 = 8.77 * 10^-4 m^3 = 877 cm^3.
- Actual Fill Ratio: f = 877 / 2,262 = 38.77% (< 50% minimum threshold!).
- Critical Wave Speed:
  v_crit = sqrt( 9.81 * 0.08 * (1 - 0.3877)^2 / 0.3877 ) = sqrt( 0.7848 * 0.3749 / 0.3877 ) = 0.871 m/s.
  At baseline v1 = 0.42 m/s, the molten metal sloshes forward, creates an open-channel hydraulic jump, and rolls over, trapping 1,385 cm^3 of ambient air inside the shot sleeve!

Solidification Modulus Discrepancy:
- Bearing Boss Section (Wall = 14 mm):
  V/A ratio = Modulus_boss = 4.2 mm.
- Adjacent Housing Wall (Wall = 3.5 mm):
  V/A ratio = Modulus_wall = 1.7 mm.
- Solidification Time Ratio:
  t_s_boss / t_s_wall = (4.2 / 1.7)^2 = 6.10!
  The thin housing wall freezes 6x faster than the bearing boss, isolating the boss from the intensification pressure circuit and creating massive shrinkage sponge porosity at the junction!

Defect Metallography Findings:
1. Gas Pockets: Smooth, spherical voids (diameter 0.4 - 1.2 mm) located near runner entry -> Trapped shot-sleeve air.
2. Shrinkage Voids: Jagged, dendritic microporosity (diameter 0.1 - 0.3 mm) at the boss-wall transition -> Isolated hot spot.
3. Hydrogen Micro-Pinhole: Diffuse 20-50 um spherical pores throughout matrix -> Inadequate melt degassing.
```

---

## 5. Implementation & Process Optimization Roadmap
1. **Optimize Shot Sleeve Filling:** Reduce sleeve diameter from $80\text{ mm}$ to $65\text{ mm}$, raising the fill ratio from $38.8\%$ to **$58.7\%$**. Slow-shot velocity optimized to $v_1 = 0.22\text{ m/s}$.
2. **Install Squeeze Pins & Copper Chill Pins in Die:** Deploy hydraulic core squeeze pins ($12\text{ mm}$ stroke) on the bearing boss triggered $1.8\text{ seconds}$ post-cavity fill, exerting $1,200\text{ bar}$ local compressive pressure to feed volumetric shrinkage.
3. **Melt Degassing Protocol:** Introduce rotary degassing using $99.999\%$ Argon gas with rotor speed $450\text{ RPM}$ for $12\text{ minutes}$, bringing dissolved hydrogen from $0.28\text{ cm}^3/100\text{g}$ down to $< 0.10\text{ cm}^3/100\text{g}$.
4. **Vacuum Assist Integration:** Install a $50\text{ mbar}$ Chill-vent vacuum system pulling cavity air out prior to metal injection.

---

## 6. Verification, Validation & Limitations
- **Verification:** Industrial computed tomography (X-ray CT) scanning of 100 consecutive production shots demonstrating pore volume fraction $< 0.35\%$ (meeting VDG P201 Grade 1 standard).
- **Leak Test Performance:** EOL pneumatic leak testing rejection rate collapsed from **8.5% to 0.22%**.
- **Limitations:** Squeeze pins require weekly maintenance to clean aluminum flash buildup and prevent pin seizure.

---

## 7. GET Technical Interview Questions & Worked Answers

### Q1: How do you differentiate between gas porosity and shrinkage porosity under scanning electron microscopy (SEM)?
**Answer:**  
- **Gas Porosity:** Appears as smooth, spherical or hemispherical voids. Under SEM, the inner cavity walls are shiny, rounded, and free of dendritic branches because the void is formed by gas expansion pushing molten liquid outward.
- **Shrinkage Porosity:** Appears as irregular, highly jagged, interconnected crevices. Under SEM, the void interior reveals exposed dendritic crystal structures (fir-tree branching) where liquid metal failed to feed between advancing solid crystals during volumetric phase contraction ($\sim 6.5\%$ volume shrinkage for aluminum).

### Q2: What is the PQ² diagram in die-casting and how does it establish the operational process window?
**Answer:**  
- The $PQ^2$ diagram plots machine hydraulic capability against die fluid flow resistance:
  - **Machine Line:** $P_{	ext{metal}} = P_{	ext{static}} - K_{	ext{machine}} \cdot Q^2$ (a downward sloping line representing available hydraulic energy).
  - **Die Line:** $P = K_{	ext{die}} \cdot Q^2 = 
rac{
ho}{2 C_d^2 A_{	ext{gate}}^2} \cdot Q^2$ (a parabola passing through origin representing flow resistance).
- The operating point is their intersection. The valid process window is bounded by:
  1. Maximum cavity fill time $t_{	ext{fill}} < 45	ext{ ms}$ (to avoid cold shuts before freezing).
  2. Maximum gate velocity $v_{	ext{gate}} < 55	ext{ m/s}$ (to prevent die soldering and erosion).
  3. Minimum intensification pressure $> 500	ext{ bar}$ (to compact micro-shrinkage).

---

## 8. Summary & Key Engineering Deliverables
- Identified low sleeve fill ratio ($38.8\%$) and isolated thermal boss modulus ($6.1\times$ wall freeze time) as joint causes of leak failure.
- Increased fill ratio to $58.7\%$, installed localized squeeze pins, and applied rotary argon degassing.
- Slashed EOL leak-test rejection from 8.5% to 0.22%, saving Rs. 54 Lakhs monthly in factory scrap costs.
