# Steel Manufacturing: Ironmaking, Steelmaking, Casting & Rolling

> **Module 04: Steel Manufacturing**  
> **Target Role:** Management Trainee (R&T)  
> **Relevance:** Comprehensive physical and chemical understanding of the steelmaking value chain from ore to coiled sheet  
> **Evidence Level:** Operational Industrial Metallurgy `[OFFICIALLY VERIFIED / TATA STEEL PROCESSES]`

---

## 1. Ironmaking: The Blast Furnace (BF) Route

The blast furnace is a counter-current chemical reactor where descending iron-bearing burden (sinter, pellets, lump ore) is reduced and melted by ascending hot reducing gases ($CO$ and $H_2$).

### A. Chemical Thermodynamics in the Blast Furnace:
1. **Combustion at Tuyeres (1900 - 2200°C):**
   $$\text{C (coke)} + \text{O}_2 \longrightarrow \text{CO}_2 \quad (\Delta H = -393.5\text{ kJ/mol})$$
   $$\text{CO}_2 + \text{C} \rightleftharpoons 2\text{CO} \quad (\text{Boudouard Reaction, Endothermic above } 1000^\circ\text{C})$$
2. **Indirect Reduction (Stack / Shaft, 400 - 900°C - Exothermic):**
   $$3\text{Fe}_2\text{O}_3 + \text{CO} \longrightarrow 2\text{Fe}_3\text{O}_4 + \text{CO}_2$$
   $$\text{Fe}_3\text{O}_4 + \text{CO} \longrightarrow 3\text{FeO} + \text{CO}_2$$
   $$\text{FeO} + \text{CO} \longrightarrow \text{Fe} + \text{CO}_2$$
3. **Direct Reduction (Bosh / Hearth, >1000°C - Highly Endothermic):**
   $$\text{FeO} + \text{C} \longrightarrow \text{Fe} + \text{CO}$$
   Requires massive thermal energy supplied by coke combustion. Reducing the direct reduction fraction ($r_d$) is the primary lever to decrease the blast furnace coke rate.
4. **Hot Metal Output Composition:**
   - Carbon: $4.0 - 4.5\text{ wt}\%$ (saturated in liquid iron at 1450°C).
   - Silicon: $0.3 - 0.7\text{ wt}\%$.
   - Manganese: $0.1 - 0.3\text{ wt}\%$.
   - Phosphorus: $0.06 - 0.12\text{ wt}\%$.
   - Sulfur: $0.03 - 0.06\text{ wt}\%$ (removed in hot metal desulfurization by injecting $Mg$ or $CaC_2$).

---

## 2. Primary Steelmaking: The Basic Oxygen Furnace (BOF / LD Converter)

Invented in Linz-Donawitz, the LD converter converts carbon-rich, impure hot metal into liquid steel by blowing high-purity supersonic oxygen (Mach 2.0 - 2.5) through a water-cooled vertical lance:

### A. Oxidation Reactions & Refining Mechanisms:
1. **Decarburization:**
   $$[\text{C}] + \frac{1}{2}\text{O}_2 \longrightarrow \text{CO(g)} \quad (90\%) \quad \text{and } [\text{C}] + \text{O}_2 \longrightarrow \text{CO}_2\text{(g)} \quad (10\%)$$
   Carbon is reduced from $\sim 4.2\%$ down to $0.03 - 0.06\%$ in approximately 15 to 18 minutes of oxygen blowing!
2. **Silicon & Manganese Oxidation:**
   $$[\text{Si}] + \text{O}_2 \longrightarrow (\text{SiO}_2) \quad \text{[Forms initial acidic slag]}$$
   $$[\text{Mn}] + \frac{1}{2}\text{O}_2 \longrightarrow (\text{MnO})$$
3. **Dephosphorization (Critical Quality Step):**
   $$2[\text{P}] + 5(\text{FeO}) + 3(\text{CaO}) \rightleftharpoons (3\text{CaO}\cdot\text{P}_2\text{O}_5) + 5\text{Fe}$$
   *Thermodynamic conditions favoring dephosphorization:*
   - **Low bath temperature** (exothermic reaction).
   - **High slag basicity** ($B = \frac{\%CaO}{\%SiO_2} \ge 3.0 - 3.5$).
   - **High oxygen potential / FeO content in slag** (15 - 25%).
   - Good slag fluidity and active bath stirring.

---

## 3. Secondary Steelmaking & Clean Steel Technology

Liquid steel tapped from the BOF contains dissolved oxygen ($300 - 800\text{ ppm}$) and is unsuitable for direct casting. Secondary refining in the ladle metallurgy furnace (LMF) and vacuum degasser (RH degasser) performs:

1. **Deoxidation (Killing of Steel):**
   - Addition of Aluminum: $2[\text{Al}] + 3[\text{O}] \longrightarrow \text{Al}_2\text{O}_3\text{(s)}$.
   - Inclusions of solid $\text{Al}_2\text{O}_3$ must be floated out into the slag using bottom inert Argon gas bubbling (porous plug in ladle).
2. **Inclusion Engineering (Calcium Treatment):**
   - Solid, angular $\text{Al}_2\text{O}_3$ inclusions clog continuous casting submerged entry nozzles (SEN).
   - Pure calcium wire injection converts solid alumina into low-melting, spherical liquid calcium aluminates ($12\text{CaO}\cdot 7\text{Al}_2\text{O}_3$), which float out readily or remain as benign, ductile inclusions that do not initiate fatigue cracks during rolling.
3. **Vacuum Degassing (RH Degasser):**
   - Lowers operating pressure to $< 1\text{ mbar}$ ($< 100\text{ Pa}$).
   - Removes dissolved Hydrogen ($[\text{H}] < 1.5\text{ ppm}$ to prevent catastrophic hydrogen-induced flaking/shatter cracks).
   - Removes Nitrogen ($[\text{N}] < 30\text{ ppm}$) and achieves ultra-low carbon ($[\text{C}] < 0.003\%$) for Interstitial-Free (IF) automotive grades.

---

## 4. Continuous Casting & Hot Strip Rolling

### A. Continuous Casting (CCM):
- Liquid steel transfers from ladle $\longrightarrow$ tundish $\longrightarrow$ oscillating water-cooled copper mold $\longrightarrow$ secondary spray cooling chamber $\longrightarrow$ unbending rolls $\longrightarrow$ torch cutoff into solid slabs.
- **Mold Powder Function:** Provides lubrication, thermal insulation, and absorbs floating non-metallic inclusions.
- **Fluid Flow in Mold:** Submerged Entry Nozzle (SEN) port geometry governs fluid jets. Instabilities at the liquid meniscus lead to mold powder entrapment, generating subsurface slag defects.

### B. Hot Rolling & Thermo-Mechanically Controlled Processing (TMCP):
1. **Reheating Furnace:** Slabs reheated to $1200 - 1250^\circ\text{C}$ to dissolve micro-alloying precipitates ($\text{Nb, Ti, V}$).
2. **Roughing Mill:** Slabs broken down into transfer bars ($30 - 50\text{ mm}$ thickness) above recrystallisation stop temperature ($T_{nr}$).
3. **Finishing Mill (TMCP Regime):** Final rolling passes executed *below* the recrystallisation stop temperature ($T_{nr} \approx 900 - 950^\circ\text{C}$). Austenite grains do not recrystallize; instead, they are flattened and pancaked, introducing dense shear bands that provide massive nucleation sites for ultrafine ferrite grains upon cooling.
4. **Run-Out Table (ROT) Cooling:** Automated laminar water cooling controls transformation temperature and phase fractions (producing Ferrite-Pearlite, Dual-Phase, or Bainitic microstructures) before coiling at $500 - 650^\circ\text{C}$.
