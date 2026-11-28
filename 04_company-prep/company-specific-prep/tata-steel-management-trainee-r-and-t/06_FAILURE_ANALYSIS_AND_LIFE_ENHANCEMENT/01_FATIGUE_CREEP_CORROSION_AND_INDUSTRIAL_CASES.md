# Failure Analysis & Material Life Enhancement

> **Module 06: Failure Analysis and Life Enhancement**  
> **Target Role:** Management Trainee (R&T)  
> **Core JD Mandate:** "Projects involving life enhancement"  
> **Key Mechanisms:** Fatigue, High-Temperature Creep, Stress Corrosion Cracking (SCC), Wear, Fractography  
> **Evidence Level:** Industrial Metallurgical Forensic Engineering `[CASE STUDY BASED]`

---

## 1. Fractography & Failure Mode Identification

Metallurgical failure analysis is industrial forensics. The fracture surface contains microscopic signatures revealing the exact root cause of component failure:

```
┌────────────────────────────────────────────────────────────────────────┐
│                   FRACTOGRAPHY CLASSIFICATION MATRIX                   │
├───────────────────────────────────┬────────────────────────────────────┤
│ 1. Ductile Overload               │ 2. Brittle Cleavage                │
│ • Microscopic: Equiaxed / sheared │ • Microscopic: Flat crystallo-     │
│   dimples from microvoid          │   graphic facet planes, river      │
│   coalescence (MVC).              │   patterns radiating from origin.  │
│ • Macroscopic: Cup-and-cone       │ • Macroscopic: Flat, granular,     │
│   geometry, significant necking.  │   zero macroscopic deformation.    │
├───────────────────────────────────┼────────────────────────────────────┤
│ 3. Fatigue Failure (Cyclic Load)  │ 4. Stress Corrosion Cracking (SCC) │
│ • Macroscopic: Beach marks        │ • Microscopic: Highly branched     │
│   (progression marks), ratchet    │   intergranular (IG) or trans-     │
│   marks at initiation sites.      │   granular (TG) cracks.            │
│ • Microscopic: Fatigue striations │ • Requirements: Tensile stress +   │
│   (each striation = 1 cycle).     │   specific corrosive environment.  │
└───────────────────────────────────┴────────────────────────────────────┘
```

---

## 2. High-Temperature Creep & Remaining Life Assessment

In blast furnace stoves, steam boiler tubes, and reheating furnace hearth rolls, components operate under steady stress at elevated homologous temperatures ($T > 0.4 - 0.5 T_m$ in Kelvin):

### A. Three Stages of Creep:
$$\epsilon_{total} = \epsilon_0 + \epsilon_{primary}(t) + \dot{\epsilon}_{steady} \cdot t + \epsilon_{tertiary}(t)$$
1. **Primary (Transient):** Creep rate decreases due to work hardening and dislocation entanglement.
2. **Secondary (Steady-State):** Balance between work hardening and dynamic recovery; minimum creep rate ($\dot{\epsilon}_s$). Governed by Norton's Power Law:
   $$\dot{\epsilon}_s = A \cdot \sigma^n \exp\left(-\frac{Q_{creep}}{R T}\right)$$
3. **Tertiary:** Accelerated creep strain rate due to grain boundary void cavitation, necking, and ultimate rupture.

### B. Life Prediction: The Larson-Miller Parameter ($LMP$):
$$LMP = T \cdot \left[ C + \log_{10}(t_r) \right] \times 10^{-3}$$
where $T$ is absolute temperature in Kelvin, $t_r$ is rupture time in hours, and $C$ is a material constant ($C \approx 20$ for low-alloy carbon steels).

---

## 3. Industrial Life-Enhancement Case Studies

### Case Study 1: Premature Fatigue Cracking of Hot Strip Mill Work Rolls
- **Problem Statement:** Forged alloy steel work rolls ($0.8\%\text{ C}, 3.0\%\text{ Cr}, 0.5\%\text{ Mo}$) failed prematurely after only 18,000 tonnes of rolling due to spalling and surface fire cracking.
- **Investigation Methodology:**
  1. Optical and SEM fractography revealed fine beach marks initiating from subsurface non-metallic alumina inclusions ($\text{Al}_2\text{O}_3$) located at the depth of maximum Hertzian contact shear stress ($z \approx 0.78 b$).
  2. Metallographic cross-sectioning showed localized thermal tempering and white-etching bands beneath the roll surface due to thermal cycling from hot steel strip contact ($1000^\circ\text{C}$) followed by high-pressure cooling water quench ($30^\circ\text{C}$).
- **Root Cause:** Subsurface rolling contact fatigue (RCF) accelerated by thermal fatigue (fire cracking) and macro-inclusions.
- **Life Enhancement Remediation:**
  - Upgraded roll material to High-Speed Steel (HSS) with $5\%\text{ V}$ forming ultrafine vanadium carbides ($VC$) and superior hot hardness.
  - Optimized work roll cooling header spray angle to reduce surface thermal gradients by $35\%$.
  - Result: Roll campaign life increased by **$240\%$** (from 18,000 to over 43,000 tonnes between grinds).

### Case Study 2: Hydrogen-Induced Stress Corrosion Cracking in Industrial Slurry Pipeline
- **Problem Statement:** A high-pressure API 5L X65 carbon steel pipeline transporting iron ore slurry suffered sudden catastrophic longitudinal rupture along the seam weld after 22 months of operation.
- **Root Cause:** Micro-structural investigation revealed micro-cracks propagating along hard, non-tempered martensite/bainite islands in the weld Heat Affected Zone (HAZ). Anaerobic sulfate-reducing bacteria (SRB) in the uninhibited slurry generated active $H_2S$, driving atomic hydrogen ($H^+$) into the steel lattice.
- **Life Enhancement Remediation:**
  - Mandated maximum HAZ hardness $\le 250\text{ HV}$ conforming to NACE MR0175 / ISO 15156.
  - Implemented post-weld heat treatment (PWHT) at $620^\circ\text{C}$ to temper all martensitic HAZ microstructures into ductile ferrite-carbide aggregates.
  - Added continuous biocide and film-forming corrosion inhibitor injection into the slurry stream.
