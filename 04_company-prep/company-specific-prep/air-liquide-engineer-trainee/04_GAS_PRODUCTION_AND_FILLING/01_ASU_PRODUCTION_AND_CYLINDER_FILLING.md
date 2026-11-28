# GAS PRODUCTION & FILLING: AIR SEPARATION UNITS, HYDROGEN & CYLINDERS

## 1. Air Separation Unit (ASU) Process Flow & Cryogenic Distillation

The Air Separation Unit (ASU) is the technological core of Air Liquide's production infrastructure, separating ambient air into high-purity oxygen ($O_2$), nitrogen ($N_2$), and argon ($Ar$) via cryogenic fractional distillation.

```mermaid
flowchart TD
    A["Ambient Air Intake"] --> B["1. Suction Filter (Particulate Removal)"]
    B --> C["2. Main Air Compressor (MAC, 5-7 bar)"]
    C --> D["3. Pre-Cooling System (Direct Contact Water Aftercooler)"]
    D --> E["4. Front-End Purification Unit (FEP / Molecular Sieve Adsorbers)"]
    E --> F["5. Main Cryogenic Heat Exchanger (Plate-Fin Brazed Aluminum - BAHX)"]
    F --> G["6. Expansion Turbine (Cryogenic Turbo-Expander for Cold Generation)"]
    G --> H["7. Double Column Distillation System (High Pressure & Low Pressure Columns)"]
    H --> I["Pure Liquid / Gaseous Products: LOX, LN2, LAr"]
```

### Critical Unit Operations:
1. **Air Compression**: Multistage centrifugal Main Air Compressor (MAC) with interstage cooling compresses ambient air to $5.5\text{ to }6.5\text{ bar(g)}$.
2. **Front-End Purification (FEP)**:
   - Twin molecular sieve adsorber vessels filled with activated alumina and synthetic zeolite (Zeolite 13X).
   - Removes water vapor ($H_2O$), carbon dioxide ($CO_2$), and trace hydrocarbons (acetylene, ethane, ethylene).
   - **Critical Process Safety Rule**: Trace acetylene ($C_2H_2$) must be removed below $0.05\text{ ppm}$. If $CO_2$ or moisture enters the cold box, it freezes at cryogenic temperatures (solid dry ice forms at $-78.5^\circ\text{C}$), clogging heat exchanger micro-passages. If hydrocarbons accumulate in the liquid oxygen boiling pool, an explosive mixture forms.
3. **Brazed Aluminum Plate-Fin Heat Exchangers (BAHX)**:
   - Compact counter-current heat exchangers inside an insulated cold box. Incoming warm purified air is chilled against departing cold product streams ($N_2, O_2$) down to $\approx -170^\circ\text{C}$.
4. **Double Column System (Linde System)**:
   - **High-Pressure (HP) Column ($\approx 5.5\text{ bar}$)**: Air separates into pure gaseous nitrogen at the top (NBP $-178^\circ\text{C}$ at 5.5 bar) and oxygen-enriched liquid air ("kettle liquid" $\approx 35\text{ to }40\%\text{ }O_2$) at the sump.
   - **Condenser-Reboiler**: Nitrogen gas from the top of the HP column condenses against boiling liquid oxygen in the sump of the LP column.
   - **Low-Pressure (LP) Column ($\approx 1.3\text{ bar}$)**: Kettle liquid throttles into the LP column; pure liquid oxygen gathers at the sump (purity $99.6\text{ to }99.8\%$), and pure nitrogen gas vents/draws from the top (purity $99.999\%$, $<1\text{ ppm }O_2$).
5. **Argon Recovery**: Crude argon column draws a sidestream from the LP column where argon concentration peaks ($\approx 8\text{ to }12\%\text{ }Ar$).

---

## 2. Low-Carbon Hydrogen Production
1. **Steam Methane Reforming (SMR)**:
   $$\text{Natural Gas / Methane: } CH_4 + H_2O \rightleftharpoons CO + 3H_2 \quad (\Delta H = +206\text{ kJ/mol, endothermic, } 850^\circ\text{C})$$
   $$\text{Water-Gas Shift (WGS): } CO + H_2O \rightleftharpoons CO_2 + H_2 \quad (\Delta H = -41\text{ kJ/mol, exothermic})$$
   - Followed by Pressure Swing Adsorption (PSA) yielding $99.999\%$ high-purity hydrogen.
   - Carbon capture technologies (Cryocap™) condense and capture up to $95\%$ of process $CO_2$.
2. **Water Electrolysis (Green Hydrogen)**:
   - Proton Exchange Membrane (PEM) and Alkaline Electrolyzers utilize renewable electricity:
   $$2H_2O + \text{Electricity} \rightarrow 2H_2 + O_2$$
   - Cryogenic compression and liquefaction at $-253^\circ\text{C}$ for bulk transportation.

---

## 3. High-Pressure Cylinder Filling Station Design & Operations

```mermaid
flowchart LR
    A["Liquid Storage Tank (LOX / LN2 / LAr)"] --> B["Cryogenic Reciprocating Pump"]
    B --> C["High-Pressure Ambient Air Vaporizer (up to 300 bar)"]
    C --> D["Automated Filling Manifold Panel"]
    D --> E["Cylinder Bank (Individual Non-Return Valves & Pigtails)"]
```

### Operational Steps:
1. **Pre-Fill Cylinder Inspection**:
   - Visual inspection for denting, gouging, heat damage, fire impingement, or neck thread wear.
   - Odor and residual pressure verification (minimum residual pressure $0.5\text{ to }1.0\text{ bar}$ required to prevent atmospheric ingress/contamination).
   - Hydrostatic stretch test validity per Gas Cylinder Rules (tested every 5 years for industrial gas cylinders).
2. **Cryogenic Pumping & Vaporization**:
   - Liquid cryogen is drawn from the bulk tank into a vacuum-jacketed reciprocating plunger pump.
   - Liquid pressure is boosted from storage pressure ($4\text{ to }8\text{ bar}$) up to filling pressure ($150\text{ to }200\text{ bar}$).
   - High-pressure liquid enters finned aluminum ambient air vaporizers, superheating back to ambient temperature before reaching the gas filling manifold.
3. **Filling Sequence & Thermodynamic Temperature Rise**:
   - Gas compresses adiabatically into cylinders, producing significant heat of compression ($T_{\text{cylinder}}$ rises up to $50\text{ to }60^\circ\text{C}$).
   - Settled pressure must be verified at $15^\circ\text{C}$ reference temperature per PESO regulations.
