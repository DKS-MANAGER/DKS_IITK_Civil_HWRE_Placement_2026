# Physical Metallurgy: Fe-C Equilibrium, TTT/CCT & Phase Transformations

> **Module 03: Metallurgy and Phase Transformations**  
> **Target Role:** Management Trainee (R&T)  
> **Core JD Mandate:** "Phase transformations during steel processing"  
> **Key Concepts:** Fe-Fe3C Phase Diagram, Lever Rule, Pearlitic/Bainitic/Martensitic Transformations, TTT/CCT Kinetics  
> **Evidence Level:** Postgraduate Materials Science & Industrial Metallurgical Practice `[ACADEMICALLY RIGOROUS]`

---

## 1. The Iron-Iron Carbide ($\text{Fe-Fe}_3\text{C}$) Phase Diagram

The metastable $\text{Fe-Fe}_3\text{C}$ equilibrium phase diagram is the foundational map governing all thermal processing and microstructural evolution in plain carbon and alloy steels:

```
Temperature (°C)
  1600 │
  1538 ├─── Liquid (L)
  1495 ├─── [Peritectic: δ + L ─► γ at 0.16% C, 1495°C]
  1394 ├─── Austenite (γ, FCC)
       │       \           /
  1147 ├────────\─────────/─── [Eutectic: L ─► γ + Fe3C at 4.30% C, 1147°C (Ledeburite)]
       │         \       /
   912 ├───       \     /
       │  \        \   /
   727 ├───\────────\─/─────── [Eutectoid: γ ─► α + Fe3C at 0.76% C, 727°C (Pearlite)]
       │ α  \        │
       │(BCC)\       │
       │      \      │
     0 └───────┴─────┴────────────────────────────► Carbon Content (wt% C)
      0.022%  0.76% 2.14%                         6.67% (Fe3C Cementite)
      [Ferrite] [Eutectoid] [Max Steel C]
```

### A. Three Key Invariant Reactions:
1. **Peritectic Reaction (at $1495^\circ\text{C}$, $0.16\text{ wt}\%\text{ C}$):**
   $$\delta\text{-ferrite } (0.09\%\text{ C}) + \text{Liquid } (0.53\%\text{ C}) \overset{\text{cooling}}{\rightleftharpoons} \gamma\text{-austenite } (0.16\%\text{ C})$$
2. **Eutectic Reaction (at $1147^\circ\text{C}$, $4.30\text{ wt}\%\text{ C}$):**
   $$\text{Liquid } (4.30\%\text{ C}) \overset{\text{cooling}}{\rightleftharpoons} \gamma\text{-austenite } (2.14\%\text{ C}) + \text{Cementite } (\text{Fe}_3\text{C}, 6.67\%\text{ C}) \quad [\text{Ledeburite}]$$
3. **Eutectoid Reaction (at $727^\circ\text{C}$, $0.76\text{ wt}\%\text{ C}$):**
   $$\gamma\text{-austenite } (0.76\%\text{ C}) \overset{\text{cooling}}{\rightleftharpoons} \alpha\text{-ferrite } (0.022\%\text{ C}) + \text{Cementite } (\text{Fe}_3\text{C}, 6.67\%\text{ C}) \quad [\text{Pearlite}]$$

### B. Steel Classification by Carbon Content:
- **Hypoeutectoid Steels ($C < 0.76\text{ wt}\%\text{ C}$):** Microstructure at room temperature consists of proeutectoid $\alpha$-ferrite (light grains) + lamellar pearlite.
- **Eutectoid Steel ($C = 0.76\text{ wt}\%\text{ C}$):** 100% lamellar pearlite (alternating thin plates of ferrite and hard cementite).
- **Hypereutectoid Steels ($0.76 < C < 2.14\text{ wt}\%\text{ C}$):** Microstructure consists of brittle proeutectoid cementite networks along prior austenite grain boundaries + pearlite.

---

## 2. Phase Fraction Calculations: The Lever Rule

The Lever Rule calculates the quantitative equilibrium mass fraction of coexisting phases in a two-phase region at temperature $T$:
$$W_{\alpha} = \frac{C_{\beta} - C_o}{C_{\beta} - C_{\alpha}}, \quad W_{\beta} = \frac{C_o - C_{\alpha}}{C_{\beta} - C_{\alpha}}$$

### Worked Problem:
Calculate the mass fractions of proeutectoid ferrite ($\alpha_{pro}$) and total pearlite ($P$), as well as total ferrite ($\alpha_{total}$) and cementite ($\text{Fe}_3\text{C}$) at room temperature ($25^\circ\text{C}$) for a typical structural automotive steel containing **$0.40\text{ wt}\%\text{ C}$**.
- Given: $C_o = 0.40\%$, $C_{\alpha,eutectoid} = 0.022\%$, $C_{\gamma,eutectoid} = 0.76\%$, $C_{Fe_3C} = 6.67\%$, $C_{\alpha,room} \approx 0.005\%$.

#### A. Microstructural Constituents Just Below $727^\circ\text{C}$:
Applying the lever rule across the tie line between proeutectoid ferrite ($0.022\%$) and eutectoid austenite ($0.76\%$):
$$W_{\alpha,pro} = \frac{C_{\gamma} - C_o}{C_{\gamma} - C_{\alpha}} = \frac{0.76 - 0.40}{0.76 - 0.022} = \frac{0.36}{0.738} = 0.4878 \quad (48.78\% \text{ Proeutectoid Ferrite})$$
$$W_{pearlite} = \frac{C_o - C_{\alpha}}{C_{\gamma} - C_{\alpha}} = \frac{0.40 - 0.022}{0.76 - 0.022} = \frac{0.378}{0.738} = 0.5122 \quad (51.22\% \text{ Pearlite})$$

#### B. Total Phase Fractions at Equilibrium ($25^\circ\text{C}$):
Applying the lever rule across the full tie line from ferrite ($0.005\%$) to cementite ($6.67\%$):
$$W_{\alpha,total} = \frac{C_{Fe_3C} - C_o}{C_{Fe_3C} - C_{\alpha}} = \frac{6.67 - 0.40}{6.67 - 0.005} = \frac{6.27}{6.665} = 0.9407 \quad (94.07\% \text{ Total Ferrite})$$
$$W_{Fe_3C} = \frac{C_o - C_{\alpha}}{C_{Fe_3C} - C_{\alpha}} = \frac{0.40 - 0.005}{6.67 - 0.005} = \frac{0.395}{6.665} = 0.0593 \quad (5.93\% \text{ Cementite})$$

---

## 3. Non-Equilibrium Phase Transformations: TTT & CCT Diagrams

Equilibrium phase diagrams assume infinitely slow cooling rates. In industrial hot strip mills, cooling rates on the Run-Out Table (ROT) range from $10^\circ\text{C/s}$ to $>100^\circ\text{C/s}$. This shifts the transformations into non-equilibrium regimes governed by **Time-Temperature-Transformation (TTT)** (isothermal) and **Continuous Cooling Transformation (CCT)** diagrams:

```
Temperature (°C)
 800 ├────────────────────────────────────────── A_e3 (Upper Critical)
     │
 727 ├────────────────────────────────────────── A_e1 (Lower Critical)
     │        \      \
 600 │         \      \  Coarse Pearlite (Slow cooling)
     │          \      \ Fine Pearlite (Moderate cooling)
 500 │           )      ) ◄─── Pearlite Nose (Max transformation rate)
     │          /      /
 400 │         /      /  Upper Bainite (Feathery ferrite + interlath Fe3C)
     │        (      (   Lower Bainite (Acicular ferrite + intralath Fe3C)
 300 ├─────────\──────\───────────────────────── M_s (Martensite Start)
     │          \      \
 150 ├───────────\──────\─────────────────────── M_f (Martensite Finish)
   0 └──────────────────────────────────────────► Time (log scale)
```

### A. The Diffusional Transformations (Pearlite & Bainite):
- **Pearlite ($550 - 727^\circ\text{C}$):** Formed by coupled cooperative growth of alternating ferrite and cementite lamellae. The interlamellar spacing ($\lambda$) decreases with increasing undercooling ($\Delta T = T_e - T$):
  $$\lambda \propto \frac{1}{\Delta T}$$
  Lower transformation temperatures yield **Fine Pearlite**, which exhibits significantly higher yield strength and hardness.
- **Bainite ($250 - 550^\circ\text{C}$):** Formed by a combination of shear (displacive) and carbon diffusion:
  - **Upper Bainite ($400 - 550^\circ\text{C}$):** Parallel ferrite laths with coarse carbide films precipitated along lath boundaries (inferior impact toughness).
  - **Lower Bainite ($250 - 400^\circ\text{C}$):** Acicular ferrite plates with extremely fine carbides precipitated *within* the ferrite plates at an angle of ~55° to the plate axis (superior strength and impact toughness).

### B. The Diffusionless Transformation: Martensite:
- When austenite is cooled faster than the **Critical Cooling Rate ($CCR$)**, carbon atoms do not have time to diffuse out of the FCC lattice.
- Instead, the FCC austenite unit cell undergoes a military, diffusionless displacive shear transition (the **Bain Distortion**) into a **Body-Centered Tetragonal (BCT)** crystal lattice.
- Because carbon atoms are trapped in the octahedral interstitial sites along one axis, the unit cell is severely distorted ($c/a > 1.0$, increasing linearly with carbon content: $c/a = 1.000 + 0.045 \times \text{wt}\%\text{ C}$).
- **Kinetics:** Athermal (independent of time; fraction transformed depends only on temperature below $M_s$):
  $$f_M = 1 - \exp\left[ -\alpha (M_s - T) \right] \quad (\text{Koistinen-Marburger Equation})$$
- **Properties:** Extremely hard, high strength, but brittle in as-quenched state due to immense internal residual microstrains and carbon supersaturation.

---

## 4. Heat Treatment of Steels & Advanced High Strength Steels (AHSS)

```
┌────────────────────────────────────────────────────────────────────────┐
│                   INDUSTRIAL STEEL HEAT TREATMENTS                     │
├───────────────────────────────────┬────────────────────────────────────┤
│ 1. Full Annealing                 │ 2. Normalising                     │
│ • Heat above A_3, furnace cool    │ • Heat above A_3, air cool         │
│ • Coarse pearlite + ferrite       │ • Fine pearlite, uniform grain size│
│ • Maximum softness & machinability│ • Higher yield strength than anneal│
├───────────────────────────────────┼────────────────────────────────────┤
│ 3. Quenching & Tempering (Q&T)    │ 4. Austempering                    │
│ • Water/oil quench to form        │ • Isothermal quench between M_s    │
│   martensite                      │   and 450°C in molten salt bath    │
│ • Temper at 200-650°C to form     │ • Forms 100% Lower Bainite         │
│   Tempered Martensite (carbides)  │ • High strength + superb toughness │
└───────────────────────────────────┴────────────────────────────────────┘
```

### Automotive Advanced High Strength Steels (AHSS):
Tata Steel is a global leader in automotive sheet steel innovation produced on Continuous Annealing Lines (CAL):
1. **Dual Phase (DP) Steels (e.g., DP600, DP800):**
   - Intercritically annealed in the $(\alpha + \gamma)$ two-phase region ($750 - 800^\circ\text{C}$) and rapidly gas-jet quenched.
   - Microstructure: Soft, ductile **ferrite matrix (~80-90%)** embedding islands of hard **martensite (~10-20%)**.
   - Characteristics: Continuous yielding (no yield point elongation), low yield-to-tensile ratio, high work-hardening rate, excellent crash energy absorption.
2. **Transformation-Induced Plasticity (TRIP) Steels:**
   - Multi-phase microstructure: Ferrite + Bainite + Metastable Retained Austenite (~10%).
   - During stamping or automotive crash deformation, the retained austenite plastically transforms to hard martensite under applied strain, delaying necking and giving extraordinary elongation (high formability).
