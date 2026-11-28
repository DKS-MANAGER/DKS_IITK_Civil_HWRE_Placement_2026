# CRYOGENIC ENGINEERING: THERMODYNAMICS, STORAGE TANKS & DESIGN CALCULATIONS

## 1. Cryogenic Temperature Definition & Physical Gas Properties
*Cryogenics* is defined technically as the science and technology of phenomena occurring below $-150^\circ\text{C}$ (123.15 K). Atmospheric air constituents liquefy only at deep cryogenic temperatures:

| Gas | Normal Boiling Point (NBP) at 1 atm | Liquid Density at NBP ($\text{kg/m}^3$) | Latent Heat of Vaporization ($kJ/kg$) | Expansion Ratio (Liquid to Gas at $15^\circ\text{C}$, 1 atm) | Primary Hazard |
|---|---|---|---|---|---|
| **Methane ($CH_4 / LNG$)** | $-161.5^\circ\text{C}$ (111.7 K) | $422.6$ | $510$ | $1 : 600$ | Flammable / Fire & Explosion |
| **Oxygen ($O_2 / LOX$)** | $-182.9^\circ\text{C}$ (90.2 K) | $1,141.0$ | $213$ | $1 : 861$ | Vigorous oxidizer / Combustion |
| **Argon ($Ar / LAr$)** | $-185.9^\circ\text{C}$ (87.3 K) | $1,395.0$ | $163$ | $1 : 842$ | Asphyxiant (heavier than air) |
| **Nitrogen ($N_2 / LN_2$)** | $-195.8^\circ\text{C}$ (77.4 K) | $808.6$ | $199$ | $1 : 694$ | Rapid Asphyxiation / Cold burn |
| **Hydrogen ($H_2 / LH_2$)** | $-252.9^\circ\text{C}$ (20.3 K) | $70.8$ | $446$ | $1 : 848$ | Wide flammability ($4\text{--}75\%$) |

---

## 2. Double-Walled Vacuum-Insulated Cryogenic Storage Tanks
Industrial gas cryogenic tanks operate as massive thermodynamic vacuum flasks (Dewar vessels):

```mermaid
flowchart TD
    subgraph CryogenicTank["Double-Walled Cryogenic Storage Vessel"]
        A["Outer Carbon Steel Vessel (Atmospheric Pressure / Vacuum Barrier)"]
        B["Annular Vacuum Space filled with Expanded Perlite / MLI"]
        C["Inner Pressure Vessel (Austenitic Stainless Steel 304/304L or 9% Ni Steel)"]
        D["Liquid Cryogen (LOX / LN2 / LAr) at -196°C to -183°C"]
        
        A --- B
        B --- C
        C --- D
    end
```

### Key Structural & Mechanical Components:
1. **Inner Vessel**:
   - Operates under internal pressure (typically 4 bar to 37 bar depending on service) at cryogenic temperatures.
   - Material: Austenitic Stainless Steel (ASTM A240 Type 304/304L) or Aluminum alloy (for low weight) or 9% Nickel steel (large atmospheric tanks). Austenitic steel retains high Charpy V-notch impact toughness without exhibiting a ductile-to-brittle transition temperature (DBTT).
2. **Outer Vessel**:
   - Operates under external vacuum pressure ($10^{-2}$ to $10^{-4}\text{ mbar}$) and ambient atmospheric pressure ($1.013\text{ bar}$).
   - Material: Structural Carbon Steel (e.g., IS 2062 / ASTM A36 / A516 Gr 70). Designed strictly for external buckling pressure per ASME Section VIII Div 1 UG-28.
3. **Annular Insulation**:
   - **Expanded Perlite**: Amorphous volcanic glass expanded at $1000^\circ\text{C}$, packed into the vacuum annulus. Provides thermal conductivity $k \approx 0.001\text{ to }0.0015\text{ W/(m}\cdot\text{K)}$ under vacuum.
   - **Multi-Layer Insulation (MLI / Superinsulation)**: Alternating layers of radiant heat reflective aluminum foil and low-conductivity glass fiber spacers, used in mobile tankers and high-performance vessels.
4. **Suspension & Support System**:
   - Low-conductivity composite support rods or stainless steel trunnions suspend the inner vessel inside the outer jacket.
   - Must allow free thermal contraction (stainless steel contracts $\approx 3\text{ mm/m}$ when cooled from $300\text{ K}$ to $77\text{ K}$) without inducing catastrophic secondary bending stresses.

---

## 3. Worked Engineering Calculations

### Calculation 1: Liquid Nitrogen Storage Capacity, Gas Equivalent & Density
**Problem Statement**:
An Air Liquide industrial gas customer requires a nominal liquid nitrogen ($LN_2$) storage tank with an inner vessel geometric volume of $V_{\text{inner}} = 50.0\text{ m}^3$. Regulations limit maximum filling volume to $95\%$ to prevent liquid hydrostatic lock upon thermal expansion.
- Liquid density at operating saturation pressure (1.2 bar abs, $-194^\circ\text{C}$): $\rho_{\text{liquid}} = 800.0\text{ kg/m}^3$.
- Gaseous nitrogen density at standard conditions ($15^\circ\text{C}$, 1 atm): $\rho_{\text{gas, std}} = 1.185\text{ kg/m}^3$.

**Step-by-step Solution**:
1. *Usable Liquid Volume*:
   $$V_{\text{liquid}} = 0.95 \times 50.0\text{ m}^3 = 47.5\text{ m}^3$$
2. *Mass of Stored Liquid Nitrogen*:
   $$M_{\text{liquid}} = V_{\text{liquid}} \times \rho_{\text{liquid}} = 47.5\text{ m}^3 \times 800.0\text{ kg/m}^3 = 38,000\text{ kg} = 38.0\text{ metric tonnes}$$
3. *Equivalent Gaseous Nitrogen Volume at NTP*:
   $$V_{\text{gas, NTP}} = \frac{M_{\text{liquid}}}{\rho_{\text{gas, std}}} = \frac{38,000\text{ kg}}{1.185\text{ kg/m}^3} = 32,067.5\text{ Nm}^3$$
4. *Standard Industrial Cylinder Equivalency*:
   A standard 47-liter water-capacity gas cylinder at 150 bar contains approximately $7.0\text{ Nm}^3$ of gas.
   $$\text{Equivalent Cylinders} = \frac{32,067.5}{7.0} \approx 4,581\text{ cylinders}$$
   *Engineering Interpretation*: A single $50\text{ m}^3$ bulk cryogenic tank replaces over 4,500 high-pressure cylinders, dramatically reducing logistics costs, leak points, and road transportation hazards.

---

### Calculation 2: Heat Ingress and Daily Boil-Off Rate (BOR)
**Problem Statement**:
The tank above has an inner vessel surface area $A = 78.5\text{ m}^2$. The annular insulation has an effective thermal conductivity under vacuum $k_{\text{eff}} = 0.0018\text{ W/(m}\cdot\text{K)}$ and insulation thickness $t = 0.25\text{ m}$.
- Ambient temperature $T_{\text{ambient}} = +40^\circ\text{C} = 313.15\text{ K}$ (peak Indian summer).
- Cryogenic temperature $T_{\text{inner}} = -196^\circ\text{C} = 77.15\text{ K}$.
- Latent heat of vaporization of $LN_2$ at operating pressure: $h_{fg} = 199.0\text{ kJ/kg} = 199,000\text{ J/kg}$.

**Step-by-step Solution**:
1. *Steady-State Heat Ingress through Insulation*:
   $$\dot{Q}_{\text{insulation}} = \frac{k_{\text{eff}} \times A \times (T_{\text{ambient}} - T_{\text{inner}})}{t}$$
   $$\dot{Q}_{\text{insulation}} = \frac{0.0018 \times 78.5 \times (313.15 - 77.15)}{0.25} = \frac{0.0018 \times 78.5 \times 236.0}{0.25} = 133.4\text{ Watts}$$
2. *Heat Leak Through Piping & Support Struts*:
   Piping and structural suspensions introduce conductive heat leak, typically contributing an additional $25\%$ of insulation heat leak:
   $$\dot{Q}_{\text{struts}} = 0.25 \times 133.4\text{ W} = 33.35\text{ W}$$
   $$\dot{Q}_{\text{total}} = 133.4 + 33.35 = 166.75\text{ Watts} = 166.75\text{ J/s}$$
3. *Heat Ingress per 24-Hour Day*:
   $$Q_{\text{day}} = \dot{Q}_{\text{total}} \times (24 \times 3600\text{ s}) = 166.75 \times 86,400 = 14,407,200\text{ J} = 14.41\text{ MJ/day}$$
4. *Mass of Liquid Nitrogen Vaporized per Day (Boil-Off Mass)*:
   $$\dot{m}_{\text{boil-off}} = \frac{Q_{\text{day}}}{h_{fg}} = \frac{14,407,200\text{ J}}{199,000\text{ J/kg}} = 72.40\text{ kg/day}$$
5. *Daily Boil-Off Rate (BOR %)*:
   $$\text{BOR (\%/day)} = \left(\frac{\dot{m}_{\text{boil-off}}}{M_{\text{liquid}}}\right) \times 100\% = \left(\frac{72.40\text{ kg}}{38,000\text{ kg}}\right) \times 100\% = 0.191\%\text{ per day}$$
   *Engineering Interpretation*: Modern vacuum-insulated cryogenic tanks achieve a guaranteed daily loss rate below $0.20\text{ to }0.25\%\text{ per day}$. If the vacuum degrades (loss of vacuum from $10^{-3}\text{ mbar}$ to atmospheric pressure), $k_{\text{eff}}$ increases by a factor of 100, causing rapid boil-off and lifting tank safety relief valves.
