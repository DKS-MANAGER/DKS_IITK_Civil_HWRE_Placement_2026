# Fundamentals of Materials Science: Crystals, Defects & Diffusion

> **Module 02: Materials Science**  
> **Target Role:** Management Trainee (R&T)  
> **Focus:** Crystal structures, point/line/planar defects, dislocations, strengthening mechanisms, and diffusion kinetics  
> **Evidence Level:** Postgraduate Engineering Rigor `[ACADEMICALLY RIGOROUS]`

---

## 1. Crystal Structures & Crystallography

Metals solidify into three primary regular periodic crystal space lattices:

```
┌────────────────────────────────────────────────────────────────────────┐
│                   PRIMARY METALLIC CRYSTAL LATTICES                    │
├───────────────────────────────────┬────────────────────────────────────┤
│ 1. Body-Centered Cubic (BCC)      │ 2. Face-Centered Cubic (FCC)       │
│ • Coordination Number (CN) = 8    │ • Coordination Number (CN) = 12    │
│ • Atomic Packing Factor (APF) =   │ • Atomic Packing Factor (APF) =    │
│   0.68                            │   0.74 (Close-packed)              │
│ • Lattice parameter: $a = 4R/\sqrt{3}$│ • Lattice parameter: $a = 2\sqrt{2}R$ │
│ • Example: $\alpha$-ferrite (room temp Fe),│ • Example: $\gamma$-austenite (912-1394°C),│
│   $\delta$-ferrite (1394-1538°C)  │   Al, Cu, Ni, Austenitic SS        │
├───────────────────────────────────┴────────────────────────────────────┤
│ 3. Hexagonal Close-Packed (HCP)                                        │
│ • Coordination Number = 12 | APF = 0.74 | $c/a = \sqrt{8/3} \approx 1.633$│
│ • Example: Titanium ($\alpha$-Ti), Zinc, Magnesium                     │
└────────────────────────────────────────────────────────────────────────┘
```

### Interstitial Solubility of Carbon in Iron:
- **Austenite (FCC):** Has larger octahedral interstitial voids located at the center of the unit cell edges and center of the cube ($r_{oct} \approx 0.414 R_{Fe} \approx 0.052\text{ nm}$). Because of this larger void volume, austenite can dissolve up to **$2.14\text{ wt}\%\text{ C}$** at 1147°C.
- **Ferrite (BCC):** The octahedral voids are distorted and smaller ($r_{oct} \approx 0.155 R_{Fe} \approx 0.019\text{ nm}$). Consequently, ferrite has an extremely low carbon solubility, dissolving a maximum of only **$0.022\text{ wt}\%\text{ C}$** at 727°C, and dropping to $<0.005\text{ wt}\%\text{ C}$ at room temperature.
- **Physical Consequence for Steel:** When austenite transforms to ferrite during cooling, carbon is forcefully expelled from the lattice to form iron carbide ($\text{Fe}_3\text{C}$, cementite) or trapped in solid solution to form supersaturated, highly distorted **BCT Martensite**.

---

## 2. Crystal Defects & Dislocation Mechanics

Real crystalline engineering materials contain structural imperfections that govern mechanical behavior:

```
Point Defects (0D)    ──► Vacancies, Interstitials (C, N), Substitutional solutes (Mn, Cr)
Line Defects (1D)     ──► Edge Dislocations (Burgers vector b ⊥ dislocation line)
                          Screw Dislocations (Burgers vector b ∥ dislocation line)
Planar Defects (2D)   ──► Grain Boundaries, Twin Boundaries, Stacking Faults, Phase Interfaces
Volume Defects (3D)   ──► Voids, Non-metallic Inclusions (Al2O3, MnS, SiO2), Gas pores
```

### Plastic Deformation by Dislocation Slip:
Plastically deforming a metal does not involve shearing entire atomic planes simultaneously (which would require theoretical shear strength $\tau_{theo} \approx G/10 \approx 10,000\text{ MPa}$). Instead, plastic flow occurs via the sequential motion of dislocations along close-packed crystallographic directions on close-packed planes (the **slip system**):
- **BCC ($\alpha$-Fe):** 48 slip systems ($\{110\}\langle 111\rangle$, $\{112\}\langle 111\rangle$, $\{123\}\langle 111\rangle$). No truly close-packed plane; high Peierls-Nabarro lattice friction stress, leading to a strong temperature dependence of yield strength and a pronounced **Ductile-to-Brittle Transition Temperature (DBTT)**.
- **FCC ($\gamma$-Fe, Al):** 12 slip systems ($\{111\}\langle 110\rangle$). Truly close-packed planes; low lattice friction, ductile even at cryogenic temperatures.

---

## 3. Strengthening Mechanisms in Steels

To increase the yield strength ($\sigma_y$) of steel, engineers must introduce barriers that hinder dislocation motion:

```
Total Yield Strength: σ_y = σ_0 + Δσ_ss + Δσ_gb + Δσ_ppt + Δσ_disloc
```

### A. Grain Boundary Strengthening (Hall-Petch Relationship):
Grain boundaries act as strong obstacles to dislocation motion. Dislocations pile up at the boundary until the concentrated stress at the tip nucleates slip in the adjacent grain:
$$\sigma_y = \sigma_0 + \frac{k_y}{\sqrt{d}}$$
where $\sigma_0$ is friction stress, $k_y$ is the Hall-Petch strengthening coefficient, and $d$ is the mean grain diameter.
- **Unique Advantage:** Grain refinement is the **ONLY strengthening mechanism that simultaneously increases strength and improves fracture toughness (lowers DBTT)**! All other strengthening mechanisms increase strength at the expense of ductility.

### B. Solid Solution Strengthening:
- **Interstitial Solid Solution:** Solute atoms like Carbon and Nitrogen sit in interstitial sites, creating severe asymmetric tetragonal lattice strain fields that strongly pin dislocations (Cottrell atmospheres, causing sharp yield points).
- **Substitutional Solid Solution:** Solute atoms like Manganese, Silicon, Nickel, and Chromium substitute for iron atoms, creating spherical strain fields that impede dislocations.

### C. Precipitation (Orowan) Hardening:
Fine, coherent or incoherent second-phase particles (e.g., Titanium carbonitrides $\text{Ti(C,N)}$, Niobium carbides $\text{NbC}$, or Vanadium carbides $\text{VC}$ in micro-alloyed steels) force dislocations to bow around them:
$$\Delta\sigma_{ppt} = \frac{0.81 M G b}{2\pi (1 - \nu)^{1/2}} \frac{\ln(x / 2b)}{\lambda - x}$$
where $\lambda$ is interparticle spacing and $x$ is particle diameter.

### D. Work Hardening (Dislocation-Dislocation Interaction):
As plastic strain increases, dislocation density ($\rho$) increases from $10^{10}\text{ m}^{-2}$ (annealed) to $10^{15}\text{ m}^{-2}$ (heavily cold worked). Dislocations interact and form entanglements, increasing yield stress per Taylor's formula:
$$\Delta\sigma_{work} = \alpha G b \sqrt{\rho}$$

---

## 4. Solid-State Diffusion (Fick's Laws)

Diffusion governs carburizing, decarburization, homogenisation, and phase transformation kinetics:

### A. Fick's First Law (Steady-State Diffusion):
$$J = -D \frac{\partial C}{\partial x}$$
where $J$ is diffusion flux ($\text{kg}\cdot\text{m}^{-2}\cdot\text{s}^{-1}$), $D$ is diffusion coefficient ($\text{m}^2/\text{s}$), and $\frac{\partial C}{\partial x}$ is concentration gradient.

### B. Fick's Second Law (Non-Steady-State Diffusion):
$$\frac{\partial C}{\partial t} = D \frac{\partial^2 C}{\partial x^2}$$
For a semi-infinite solid with constant surface concentration $C_s$ and initial concentration $C_o$:
$$\frac{C(x,t) - C_o}{C_s - C_o} = 1 - \text{erf}\left(\frac{x}{2\sqrt{Dt}}\right)$$
where $\text{erf}(z)$ is the Gaussian Error Function.

### C. Temperature Dependence (Arrhenius Equation):
$$D = D_0 \exp\left(-\frac{Q_d}{R T}\right)$$
where $Q_d$ is the activation energy for diffusion ($\text{J/mol}$), $R = 8.314\text{ J/mol}\cdot\text{K}$, and $T$ is absolute temperature.

---

## 5. Design-Oriented Numerical: Carburization Depth in Steel

### Problem Statement:
A low-carbon steel component with initial uniform carbon concentration $C_o = 0.20\text{ wt}\%\text{ C}$ is subjected to gas carburizing at $T = 950^\circ\text{C}$ ($1223\text{ K}$) in an atmosphere that maintains a constant surface carbon content $C_s = 1.00\text{ wt}\%\text{ C}$.
- The diffusion coefficient of carbon in FCC austenite at $950^\circ\text{C}$ is $D = 1.28 \times 10^{-11}\text{ m}^2/\text{s}$.
Calculate the treatment time $t$ (in hours) required to achieve a carbon concentration of $C(x,t) = 0.60\text{ wt}\%\text{ C}$ at a depth of $x = 1.20\text{ mm}$ ($1.2 \times 10^{-3}\text{ m}$) below the surface.

### Solution:
1. **Governing Equation (Fick's Second Law):**
   $$\frac{C(x,t) - C_o}{C_s - C_o} = 1 - \text{erf}(z) \quad \text{where } z = \frac{x}{2\sqrt{Dt}}$$
2. **Substitute Concentrations:**
   $$\frac{0.60 - 0.20}{1.00 - 0.20} = \frac{0.40}{0.80} = 0.500$$
   $$1 - \text{erf}(z) = 0.500 \implies \text{erf}(z) = 0.500$$
3. **Invert Error Function:**
   From standard error function tables:
   - For $z = 0.45$, $\text{erf}(0.45) = 0.4755$.
   - For $z = 0.50$, $\text{erf}(0.50) = 0.5205$.
   By linear interpolation:
   $$z = 0.45 + \frac{0.500 - 0.4755}{0.5205 - 0.4755} \times (0.50 - 0.45) = 0.45 + \frac{0.0245}{0.0450} \times 0.05 = 0.45 + 0.0272 = 0.4772$$
4. **Solve for Time $t$:**
   $$z = \frac{x}{2\sqrt{Dt}} \implies \sqrt{Dt} = \frac{x}{2z} = \frac{1.20 \times 10^{-3}}{2 \times 0.4772} = 1.2573 \times 10^{-3}\text{ m}$$
   $$Dt = (1.2573 \times 10^{-3})^2 = 1.5809 \times 10^{-6}\text{ m}^2$$
   $$t = \frac{1.5809 \times 10^{-6}}{1.28 \times 10^{-11}} = 123,508\text{ seconds}$$
   $$t = \frac{123,508}{3600} = 34.31\text{ hours}$$

**Engineering Interpretation:** Achieving a $1.2\text{ mm}$ case depth at $950^\circ\text{C}$ requires $34.3\text{ hours}$. In industrial practice at Tata Steel, increasing the carburizing furnace temperature to $1000^\circ\text{C}$ exponentially increases $D$ (by ~70%), reducing furnace cycle time to under $20\text{ hours}$ and saving massive electrical and fuel energy.
