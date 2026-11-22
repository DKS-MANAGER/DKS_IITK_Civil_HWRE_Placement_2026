# Reference Library: Indian & International Technical Standards and Design Codes

This directory contains verified engineering standards, government manuals, and official design codes from BIS, IRC, CWC, and MoRTH governing Civil Engineering, Hydraulics, and Infrastructure practice.

---

## 1. Bureau of Indian Standards (BIS)

### [STD-IS456] IS 456: 2000 - Plain and Reinforced Concrete - Code of Practice
- **Issuing Body:** Bureau of Indian Standards (Fourth Revision, Reaffirmed 2021)
- **Key Clauses:**
  - Clause 6: Concrete grades (M20 to M80), characteristic strength $f_{ck}$, modulus of elasticity $E_c = 5000\sqrt{f_{ck}}$ MPa.
  - Clause 26.5: Minimum and maximum reinforcement for beams, slabs, and columns ($p_{t,min} = 0.85/f_y$, maximum $0.04 b D$).
  - Clause 38: Limit State of Collapse - Flexure (Assumptions, parabolic-rectangular stress block, depth of neutral axis $x_{u,max}/d = 0.53, 0.48, 0.46$ for Fe 250, 415, 500, limiting moment capacity $M_{u,lim} = 0.36 f_{ck} b x_u (d - 0.42 x_u)$).
  - Clause 40: Limit State of Collapse - Shear (Design shear strength $\tau_c$, maximum shear strength $\tau_{c,max}$, nominal shear stress $\tau_v = V_u / (b d)$).
  - Annex C: Limit State of Serviceability (Deflection control, span-to-depth ratios: cantilever 7, simply supported 20, continuous 26).
- **Interview Relevance:** Standard civil technical rounds test IS 456 assumptions, singly vs. doubly reinforced beam behaviour, and crack width limits.
- **Repository Usage:** `05_interview/technical/civil/`, `05_interview/mock-interviews/mock-tests/mock-test-civil-general.md`.

### [SRC-IS800] IS 800: 2007 - General Construction in Steel - Code of Practice
- **Issuing Body:** Bureau of Indian Standards (Third Revision, Reaffirmed 2017)
- **Key Clauses:**
  - Section 5: Limit State Design Method (Partial safety factors for materials $\gamma_{m0} = 1.10, \gamma_{m1} = 1.25, \gamma_{mf} = 1.25$).
  - Section 7: Design of Compression Members (Column buckling curves a, b, c, d based on imperfection factor $\alpha$, effective slenderness ratio $\lambda = KL/r$, Euler buckling formula).
  - Section 8: Design of Members Subject to Bending (Laterally supported vs. unsupported beams, lateral-torsional buckling moment $M_{cr}$).
  - Section 10: Connections (Bolted connections, pitch, gauge, edge distances, weld throat thickness $t = 0.7 s$).
- **Interview Relevance:** Structural engineering placement interviews for L&T, Tata Consulting Engineers, Ramboll, and Jacobs.
- **Repository Usage:** `05_interview/technical/civil/`, `05_interview/mock-interviews/mock-tests/mock-test-structural.md`.

---

## 2. Indian Roads Congress (IRC) & MoRTH Codes

### [STD-IRC05] IRC:5-2015 - Standard Specifications and Code of Practice for Road Bridges, Section I - General Features of Design
- **Issuing Body:** Indian Roads Congress
- **Key Clauses:**
  - Clause 103: Catchment area, rainfall intensity, and design flood discharge calculation.
  - Clause 106: Determination of design discharge using empirical formulas (Dickens: $Q = C_D A^{3/4}$, Ryves: $Q = C_R A^{2/3}$, Inglis: $Q = \frac{124 A}{\sqrt{A+10.4}}$).
  - Clause 107: Linear waterway determination (Lacey's formula $W = 4.75\sqrt{Q}$, regime conditions, bridge constriction ratio).
- **Interview Relevance:** Hydraulic design of bridges, afflux calculation, and waterway sizing.
- **Repository Usage:** `05_interview/technical/hwre/`, `05_interview/project-defense/thesis-defense-guide.md`.

### [STD-IRC78] IRC:78-2014 - Standard Specifications and Code of Practice for Road Bridges, Section VII - Foundations and Substructure
- **Issuing Body:** Indian Roads Congress
- **Key Clauses:**
  - Clause 703: Scour considerations for bridge design.
  - Clause 703.2: Lacey's Mean Regime Scour Depth:
    $$d_{sm} = 0.473 \left(\frac{Q}{f}\right)^{1/3}$$
    where $f = 1.76 \sqrt{d_{50}}$ (in mm) is Lacey's silt factor.
  - Clause 703.3: Maximum design scour depths for various bridge elements:
    - Straight reach: $1.25 \times d_{sm}$
    - Moderate bend: $1.50 \times d_{sm}$
    - Severe bend: $1.75 \times d_{sm}$
    - Piers: $2.00 \times d_{sm}$
    - Abutments: $1.27 \times d_{sm}$ (with guide bunds) to $1.50 \times d_{sm}$
  - Minimum foundation grip length requirement ($D_{grip} \ge \frac{1}{3} d_{max}$).
- **Interview Relevance:** Cornerstone reference for bridge scour analysis, pier design, and foundation safety evaluations.
- **Repository Usage:** `05_interview/project-defense/thesis-defense-guide.md`, `05_interview/technical/hwre/`.

### [STD-MORTH] MoRTH Specifications for Road and Bridge Works
- **Issuing Body:** Ministry of Road Transport and Highways (5th Revision, 2013)
- **Key Sections:** Section 1000 (Materials for Structures), Section 1200 (Substructure), Section 2500 (River Training and Protection Works - riprap sizing, guide bunds, launching aprons).
- **Interview Relevance:** Highway and bridge infrastructure consulting rounds.
- **Repository Usage:** `05_interview/technical/civil/`, `05_interview/mock-interviews/mock-tests/mock-test-transportation.md`.

---

## 3. Central Water Commission (CWC) & IMD Standards

### [STD-CWC01] CWC Flood Estimation Reports & Guidelines
- **Issuing Body:** Hydrology Studies Organisation, Central Water Commission, New Delhi
- **Key Methodologies:** Regional unit hydrograph derivation for sub-zones of India, design storm estimation, 25-year and 100-year return period bridge flood guidelines.
- **Interview Relevance:** Water resources infrastructure planning and hydrological safety audits.
- **Repository Usage:** `05_interview/technical/hwre/`, `05_interview/project-defense/project-defense-guide.md`.

### [STD-FAO56] FAO Irrigation and Drainage Paper No. 56: Crop Evapotranspiration
- **Issuing Body:** Food and Agriculture Organization of the United Nations (FAO, Rome, 1998)
- **Key Methodologies:**
  - The FAO-56 Penman-Monteith equation for reference crop evapotranspiration ($ET_0$):
    $$ET_0 = \frac{0.408 \Delta (R_n - G) + \gamma \frac{900}{T+273} u_2 (e_s - e_a)}{\Delta + \gamma(1 + 0.34 u_2)}$$
  - Psychrometric constant $\gamma = \frac{C_p P}{\epsilon \lambda}$.
  - Slope of saturation vapour pressure curve $\Delta$.
  - Saturation vapour pressure deficit $(e_s - e_a)$.
- **Interview Relevance:** Directly backs candidate's FAO-56 PET modeling project; candidate must explain thermodynamic derivation of aerodynamic and radiation terms.
- **Repository Usage:** `05_interview/project-defense/project-defense-guide.md`, `05_interview/technical/hwre/`.

