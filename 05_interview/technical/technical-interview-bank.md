# Technical Interview Master Bank: IITK Postgraduate Question Trees

> **Domain:** Core Civil Engineering, Hydraulics & Water Resources Engineering (HWRE), CFD & Environmental Fluid Mechanics  
> **Target Standard:** IIT Kanpur Postgraduate Placement Interviews, R&D Technology Centers, PSU Selection Boards, and Engineering Consulting Desks  
> **Pedagogical Structure:** Multi-Tier Interviewer Branching Trees · Physical Derivations · Assumptions & Failure Modes · Numerical Modeling Caveats

---

## 🧭 Master Navigation & Domain Distribution

| Section | Focus Domain | Primary Pedagogical Scope | Key Reference Standards |
| :---: | :--- | :--- | :--- |
| **1** | Fluid Mechanics & Hydrodynamics | Navier-Stokes, Boundary Layers, Vortex Dynamics, Potential Flow | White (2016), Kundu & Cohen [SRC-FM01] |
| **2** | Open Channel Flow & Structures | GVF Profiles, Hydraulic Jumps, Specific Energy, Spillway Hydraulics | Chow (1959) [SRC-OCH01], Subramanya [SRC-OCH02] |
| **3** | Turbulence & CFD Modeling | RANS Closure, SST $k-\omega$, FVM Discretization, PISO/SIMPLE, GCI | Ferziger [SRC-CFD01], Versteeg [SRC-CFD02] |
| **4** | Sediment Transport & Fluvial Scour | Shields Diagram, Rouse Concentration, Pier/Abutment Scour, Lacey | Garde & Ranga Raju [SRC-SED01], IRC:78 [STD-IRC78] |
| **5** | Hydrology & Water Resources | Muskingum Routing, Unit Hydrograph Theory, Penman-Monteith, IDF | Subramanya (2019) [SRC-HYD01], FAO-56 [STD-FAO56] |

---

## Section 1: Fluid Mechanics & Hydrodynamics

### Branching Question Tree 1.1: The Navier-Stokes Equations & Stress Tensors
- **Primary Interviewer Query:** "Derive the Navier-Stokes momentum equation from first principles and explain the physical origin of each term."
  - **Level 1 (Core Concept):**
    The momentum equation expresses Newton's Second Law ($\sum \mathbf{F} = \frac{d(m\mathbf{v})}{dt}$) applied to an infinitesimal fluid control volume:
    $$\rho \frac{D\mathbf{u}}{Dt} = \rho \left( \frac{\partial \mathbf{u}}{\partial t} + (\mathbf{u} \cdot \nabla)\mathbf{u} \right) = -\nabla p + \nabla \cdot \boldsymbol{\tau} + \rho \mathbf{g}$$
    - $\rho \frac{\partial \mathbf{u}}{\partial t}$: Local temporal acceleration (unsteadiness).
    - $\rho (\mathbf{u} \cdot \nabla)\mathbf{u}$: Convective acceleration (non-linear spatial advection).
    - $-\nabla p$: Isotropic thermodynamic pressure gradient force.
    - $\nabla \cdot \boldsymbol{\tau}$: Viscous surface shear and normal stress tensor divergence.
    - $\rho \mathbf{g}$: External body force field (gravity).
  - **Level 2 (Constitutive Relations & Stokes Hypothesis):**
    For a Newtonian, isotropic fluid, the viscous stress tensor $\tau_{ij}$ is linearly proportional to the rate of deformation tensor $S_{ij} = \frac{1}{2}\left( \frac{\partial u_i}{\partial x_j} + \frac{\partial u_j}{\partial x_i} \right)$:
    $$\tau_{ij} = 2\mu S_{ij} + \lambda (\nabla \cdot \mathbf{u}) \delta_{ij}$$
    Stokes' hypothesis assumes bulk viscosity $\kappa = \lambda + \frac{2}{3}\mu = 0$, leading to $\lambda = -\frac{2}{3}\mu$. For incompressible flow ($\nabla \cdot \mathbf{u} = 0$), the viscous divergence simplifies strictly to $\mu \nabla^2 \mathbf{u}$.
  - **Level 3 (Interviewer Counter-Question & Failure Modes):**
    *"When does the Boussinesq assumption fail in free shear flows, and when does Stokes' hypothesis break down?"*
    - **Physical Defense:** Stokes' hypothesis ($\lambda = -\frac{2}{3}\mu$) breaks down in high-frequency acoustic wave attenuation, shock waves, and polyatomic gases with vibrational relaxation where bulk viscosity $\kappa > 0$. The Boussinesq turbulent hypothesis fails in flows with strong streamline curvature, rotational swirl, strong adverse pressure gradients, and highly anisotropic Reynolds stress fields.

---

## Section 2: Open Channel Flow & Hydraulic Structures

### Branching Question Tree 2.1: Gradually Varied Flow (GVF) & Profile Classification
- **Primary Interviewer Query:** "Derive the dynamic equation of Gradually Varied Flow and classify all 12 surface profiles."
  - **Level 1 (Differential Formulation):**
    Total head at any channel section is $H = z + y + \frac{\alpha V^2}{2g}$. Differentiating with respect to longitudinal distance $x$:
    $$\frac{dH}{dx} = \frac{dz}{dx} + \frac{dy}{dx} + \frac{d}{dx}\left(\frac{\alpha Q^2}{2g A^2}\right)$$
    Since $\frac{dH}{dx} = -S_f$ (energy slope) and $\frac{dz}{dx} = -S_0$ (bed slope), and noting $\frac{dA}{dx} = T \frac{dy}{dx}$:
    $$-S_f = -S_0 + \frac{dy}{dx} - \frac{\alpha Q^2 T}{g A^3} \frac{dy}{dx}$$
    Rearranging yields the standard GVF differential equation:
    $$\frac{dy}{dx} = \frac{S_0 - S_f}{1 - Fr^2}$$
    where $Fr^2 = \frac{\alpha Q^2 T}{g A^3}$.
  - **Level 2 (Slope Classifications & Profile Topologies):**
    - **Mild Slope ($S_0 < S_c$, $y_n > y_c$):**
      - $M_1$ ($y > y_n > y_c$): Backwater curve behind a dam; $\frac{dy}{dx} > 0$.
      - $M_2$ ($y_n > y > y_c$): Drawdown curve toward a free overfall; $\frac{dy}{dx} < 0$.
      - $M_3$ ($y_n > y_c > y$): Flow issuing from a sluice gate into mild channel; $\frac{dy}{dx} > 0$.
    - **Steep Slope ($S_0 > S_c$, $y_c > y_n$):**
      - $S_1$ ($y > y_c > y_n$): Hydraulic jump transition downstream; $\frac{dy}{dx} > 0$.
      - $S_2$ ($y_c > y > y_n$): Flow transitioning from mild to steep; $\frac{dy}{dx} < 0$.
      - $S_3$ ($y_c > y_n > y$): Sluice gate outflow into steep channel; $\frac{dy}{dx} > 0$.
    - **Critical ($C_1, C_3$), Horizontal ($H_2, H_3$), Adverse ($A_2, A_3$).**
  - **Level 3 (Interviewer Counter-Question):**
    *"Why cannot an $M_1$ profile transition continuously into an $S_1$ profile without passing through a hydraulic jump or critical section?"*
    - **Physical Defense:** The GVF differential equation exhibits a mathematical singularity at $Fr = 1$ ($1 - Fr^2 = 0$). Transitioning from subcritical ($Fr < 1$) to supercritical ($Fr > 1$) requires either a critical depth control point (weir/fall) where $S_0 = S_f$ simultaneously (smooth critical transition), or a rapid, non-hydrostatic discontinuous dissipation of energy via a hydraulic jump.

---

## Section 3: Turbulence Modeling & Computational Fluid Dynamics (CFD)

### Branching Question Tree 3.1: Two-Equation Turbulence Closure (SST $k-\omega$)
- **Primary Interviewer Query:** "Explain why Menter's SST $k-\omega$ model is superior to standard $k-\varepsilon$ for separated aerodynamic and hydraulic flows."
  - **Level 1 (The Stagnation & Separation Failure of $k-\varepsilon$):**
    The standard $k-\varepsilon$ model uses Launder and Spalding's formulation where eddy viscosity is $\nu_t = C_\mu \frac{k^2}{\varepsilon}$. In stagnation flows (e.g., flow hitting the upstream face of a bridge pier or deck), the strain rate $S$ is very high. Because standard $k-\varepsilon$ does not bound eddy viscosity, turbulent kinetic energy production $P_k = \nu_t S^2$ explodes unphysically. This excessive turbulent viscosity suppresses natural boundary layer separation.
  - **Level 2 (The SST Formulation & Cross-Diffusion Blending):**
    Menter's SST model combines the best features of Wilcox $k-\omega$ near walls and standard $k-\varepsilon$ in the freestream using a blending function $F_1$:
    $$\frac{\partial (\rho k)}{\partial t} + \nabla \cdot (\rho \mathbf{u} k) = \tilde{P}_k - \beta^* \rho k \omega + \nabla \cdot [(\mu + \sigma_k \mu_t)\nabla k]$$
    $$\frac{\partial (\rho \omega)}{\partial t} + \nabla \cdot (\rho \mathbf{u} \omega) = \alpha \frac{\omega}{k} \tilde{P}_k - \beta \rho \omega^2 + \nabla \cdot [(\mu + \sigma_\omega \mu_t)\nabla \omega] + 2(1 - F_1)\frac{\rho \sigma_{\omega 2}}{\omega} \nabla k \cdot \nabla \omega$$
    - Near the wall ($F_1 = 1$): Blends to Wilcox $k-\omega$, directly integrating through the sublayer without damping functions.
    - Far from the wall ($F_1 = 0$): Cross-diffusion term transforms $\omega$ into $\varepsilon$, eliminating Wilcox's infamous freestream sensitivity.
  - **Level 3 (The Shear Stress Limiter):**
    The crucial feature is the Bradshaw assumption: Reynolds shear stress in boundary layers is bounded by turbulent kinetic energy ($\tau = \rho a_1 k$). To enforce this, eddy viscosity is capped:
    $$\nu_t = \frac{a_1 k}{\max(a_1 \omega, S F_2)}$$
    This prevents premature reattachment and resolves separated wakes behind bridge decks and girders with high fidelity.

---

## Section 4: Sediment Transport & Fluvial Scour Mechanics

### Branching Question Tree 4.1: Incipient Motion & The Shields Diagram
- **Primary Interviewer Query:** "Walk me through the theoretical derivation of the Shields diagram and how critical bed shear stress is determined."
  - **Level 1 (Dimensional Analysis & Physical Balances):**
    Sediment incipient motion is governed by fluid density $\rho$, dynamic viscosity $\mu$, sediment density $\rho_s$, median diameter $d_{50}$, gravity $g$, and bed shear stress $\tau_b$.
    By Buckingham $\pi$ theorem, these 6 variables with 3 fundamental dimensions yield 2 dimensionless groups:
    1. **Shields Parameter (Entrainment Function):**
       $$\theta = \frac{\tau_b}{(\rho_s - \rho) g d_{50}}$$
    2. **Particle Reynolds Number (Boundary Roughness Re):**
       $$Re_* = \frac{u_* d_{50}}{\nu} = \frac{\sqrt{\tau_b / \rho} \cdot d_{50}}{\nu}$$
  - **Level 2 (Regimes of the Shields Curve):**
    - **Hydraulically Smooth ($Re_* < 2$):** Sediment grain is submerged within the viscous sublayer ($\delta_v \approx 11.6 \nu / u_*$). Viscous shear forces dominate; $\theta_c \propto Re_*^{-1}$.
    - **Transition Regime ($2 \le Re_* \le 70$):** Viscous sublayer thickness is comparable to grain diameter. Form drag and viscous skin friction both contribute; $\theta_c$ reaches a minimum of $\approx 0.030$ at $Re_* \approx 10$.
    - **Hydraulically Rough ($Re_* > 70$):** Viscous sublayer completely broken down. Form drag over grain irregularities dominates entirely. $\theta_c$ becomes constant independent of viscosity:
      $$\theta_c \approx 0.045 - 0.060$$
  - **Level 3 (Interviewer Counter-Question on Lacey Scour):**
    *"Why is Lacey's regime depth formula $R = 0.473(Q/f)^{1/3}$ widely criticized by modern hydrodynamic researchers despite being mandated in IRC:78-2014?"*
    - **Physical Defense:** Lacey's formula is purely empirical, calibrated in 1930 for stable unconstricted irrigation canals in alluvium. It assumes a fixed regime silt factor $f = 1.76 \sqrt{d_{mm}}$ and zero structural obstruction. It has no physical terms for approach Froude number, superstructure submergence, 3D vortex shedding, or bed pressure gradients. Mandating Lacey for constricted submerged bridge crossings risks severe under-prediction of foundation scour depths during extreme design floods.

---

## Section 5: Catchment Hydrology & Groundwater Hydraulics

### Branching Question Tree 5.1: The Muskingum Flood Routing Method
- **Primary Interviewer Query:** "Derive the Muskingum flood routing equations and explain the physical meaning of parameters $K$ and $x$."
  - **Level 1 (Storage Equation & Discretization):**
    The Muskingum method models reach storage $S$ as a combination of prism storage ($K O$) and wedge storage ($K x [I - O]$):
    $$S = K [x I + (1 - x) O]$$
    - $K$: Storage time constant, physically representing the travel time of the flood wave through the reach ($K \approx L / c_w$, where $c_w$ is wave celerity).
    - $x$: Dimensionless weighting factor ($0 \le x \le 0.5$). For pure reservoir storage without wedge backwater, $x = 0$. For natural alluvial rivers, $x \approx 0.2 - 0.3$. For frictionless translation without attenuation, $x = 0.5$.
  - **Level 2 (Finite Difference Routing Recurrence):**
    Combining the storage equation with continuity $\frac{I_1 + I_2}{2} - \frac{O_1 + O_2}{2} = \frac{S_2 - S_1}{\Delta t}$:
    $$O_2 = C_0 I_2 + C_1 I_1 + C_2 O_1$$
    where:
    $$C_0 = \frac{-K x + 0.5 \Delta t}{K (1 - x) + 0.5 \Delta t}, \quad C_1 = \frac{K x + 0.5 \Delta t}{K (1 - x) + 0.5 \Delta t}, \quad C_2 = \frac{K (1 - x) - 0.5 \Delta t}{K (1 - x) + 0.5 \Delta t}$$
    Conservation of mass requires: $C_0 + C_1 + C_2 = 1.0$.
  - **Level 3 (Numerical Stability & Negative Outflows):**
    *"Under what conditions does the Muskingum method produce unphysical negative outflow peaks ($C_0 < 0$)?"*
    - **Physical Defense:** $C_0 < 0$ occurs when $\Delta t < 2 K x$. To prevent negative dip in the initial hydrograph and ensure numerical stability, time step selection must strictly satisfy:
      $$2 K x < \Delta t < K$$
      If $\Delta t$ violates this criterion, the reach must be segmented into $n$ sub-reaches such that $K_{sub} = K / n$.

---

## Section 6: Traceable Reference Registry

- **[SRC-FM01]** White, F. M., *Fluid Mechanics*, 8th Ed., McGraw-Hill, 2016.
- **[SRC-OCH01]** Chow, V. T., *Open-Channel Hydraulics*, McGraw-Hill, 1959.
- **[SRC-OCH02]** Subramanya, K., *Flow in Open Channels*, 5th Ed., McGraw-Hill India, 2019.
- **[SRC-CFD01]** Ferziger, J. H., Peri\u0107, M., and Street, R. L., *Computational Methods for Fluid Dynamics*, 4th Ed., Springer, 2020.
- **[SRC-CFD02]** Versteeg, H. K., and Malalasekera, W., *An Introduction to Computational Fluid Dynamics: The Finite Volume Method*, 2nd Ed., Pearson, 2007.
- **[SRC-SED01]** Garde, R. J., and Ranga Raju, K. G., *Mechanics of Sediment Transportation and Alluvial Stream Problems*, 3rd Ed., New Age International, 2000.
- **[SRC-HYD01]** Subramanya, K., *Engineering Hydrology*, 4th Ed., McGraw-Hill India, 2019.
- **[STD-IRC78]** Indian Roads Congress, *IRC:78-2014: Standard Specifications and Code of Practice for Road Bridges, Section VII*, New Delhi.
- **[STD-FAO56]** Allen, R. G. et al., *FAO Irrigation and Drainage Paper No. 56: Crop Evapotranspiration*, FAO, Rome.
