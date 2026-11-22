# Reference Library: Books and Authoritative Textbooks



This library documents all primary, secondary, and authoritative textbook references supporting the IIT Kanpur Civil Engineering & HWRE placement interview preparation curriculum.



---



## 1. Fluid Mechanics & Open-Channel Hydraulics



### [SRC-FM01] Fluid Mechanics

- **Author(s):** Frank M. White

- **Edition:** 8th Edition (verified)

- **Key Sections:** 

  - Chapter 3: Integral Relations for a Control Volume (Conservation of Mass, Linear Momentum, Energy).

  - Chapter 6: Viscous Flow in Ducts (Moody Chart, Colebrook-White equation, Darcy-Weisbach friction factor, minor losses).

  - Chapter 7: Flow Past Immersed Bodies (Boundary layer equations, laminar vs. turbulent boundary layer growth, displacement and momentum thickness, drag and lift coefficients, separation mechanisms).

  - Chapter 8: Potential Flow and Computational Fluid Dynamics.

- **Interview Relevance:** Core civil and HWRE interviewers test Navier-Stokes derivation, control volume analysis for sluice gates, and boundary layer separation around submerged bridge decks.

- **Repository Usage:** `05_interview/technical/hwre/`, `05_interview/technical/cfd/`, `05_interview/project-defense/thesis-defense-guide.md`.



### [SRC-FM02] Fluid Mechanics: Fundamentals and Applications

- **Author(s):** Yunus A. Cengel and John M. Cimbala

- **Edition:** 4th Edition (verified)

- **Key Sections:**

  - Chapter 9: Differential Analysis of Fluid Flow (Continuity, Navier-Stokes in Cartesian and Cylindrical coordinates).

  - Chapter 10: Approximate Solutions of the Navier-Stokes Equation (Creeping flow, Inviscid flow, Irrotational flow, Boundary layer approximation).

  - Chapter 11: External Flow: Drag and Lift (Form drag vs. skin friction, vortex shedding, Strouhal number).

- **Interview Relevance:** Intuitive physical explanations of pressure drag, streamline contours, and vorticity generation.

- **Repository Usage:** `05_interview/technical/hwre/`, `05_interview/technical/cfd/`.



### [SRC-OCH01] Open-Channel Hydraulics

- **Author(s):** Ven Te Chow

- **Edition:** Classic McGraw-Hill Edition (verified)

- **Key Sections:**

  - Chapter 3: Energy and Momentum Principles (Specific energy curve, critical depth $y_c = \sqrt[3]{q^2/g}$, alternating and conjugate depths, momentum function $M = y^2/2 + q^2/(gy)$).

  - Chapter 9 & 10: Gradually Varied Flow (Water surface profile classification: $M_1, M_2, M_3, S_1, S_2, S_3, C_1, C_3, H_2, H_3, A_2, A_3$, standard step method).

  - Chapter 15: Rapidly Varied Flow (Classical hydraulic jump on horizontal floors, Belanger equation: $y_2/y_1 = \frac{1}{2}(\sqrt{1 + 8Fr_1^2} - 1)$, energy dissipation $E_L = (y_2 - y_1)^3 / (4y_1 y_2)$).

- **Interview Relevance:** Fundamental for HWRE technical rounds; drawing GVF profiles across break of grade is mandatory.

- **Repository Usage:** `05_interview/technical/hwre/`, `05_interview/mock-interviews/mock-tests/mock-test-water-resources.md`.



### [SRC-OCH02] Flow in Open Channels

- **Author(s):** K. Subramanya

- **Edition:** 5th Edition, McGraw-Hill India (verified)

- **Key Sections:**

  - Chapter 2: Energy-Depth Relationships.

  - Chapter 4: Uniform Flow (Manning's equation $V = \frac{1}{n} R^{2/3} S_0^{1/2}$, Chezy equation, hydraulically most efficient sections).

  - Chapter 6: Gradually Varied Flow Computations (Direct integration, direct step method).

  - Chapter 7: Rapidly Varied Flow - Hydraulic Jumps.

  - Chapter 8: Waves and Surges in Open Channels (Celerity $c = \sqrt{gy}$).

- **Interview Relevance:** Standard reference for all Indian engineering examinations and core PSU/infrastructure interviews (L&T, Tata Projects, WAPCOS).

- **Repository Usage:** `05_interview/technical/hwre/`, `05_interview/technical/technical-interview-bank.md`.



---



## 2. Hydrology & Water Resources Engineering



### [SRC-HYD01] Engineering Hydrology

- **Author(s):** K. Subramanya

- **Edition:** 4th Edition, McGraw-Hill India (verified)

- **Key Sections:**

  - Chapter 2: Precipitation (Hyetograph analysis, Double-Mass curve for data consistency, Thiessen polygon & Isohyetal methods).

  - Chapter 3: Abstractions from Precipitation (Infiltration indices $\Phi$-index and $W$-index, Horton's infiltration equation $f_t = f_c + (f_0 - f_c)e^{-kt}$).

  - Chapter 4: Streamflow Measurement (Stage-discharge relationship, Area-velocity method, Salt-dilution method).

  - Chapter 6: Hydrographs (Unit Hydrograph theory, Sherman's assumptions: time invariance and linear response, S-curve derivation, synthetic unit hydrograph - Snyder's method).

  - Chapter 7: Flood Routing (Muskingum hydrological routing: $S = K[Ix + (1-x)Q]$, modified Puls method).

- **Interview Relevance:** Essential for water resources design roles, river basin modelling, and flood forecasting.

- **Repository Usage:** `05_interview/technical/hwre/`, `05_interview/project-defense/project-defense-guide.md`.



### [SRC-HYD02] Applied Hydrology

- **Author(s):** Ven Te Chow, David R. Maidment, Larry W. Mays

- **Edition:** McGraw-Hill International (verified)

- **Key Sections:**

  - Chapter 9: Catchment Hydrology and Hydrologic Frequency Analysis (Extreme Value Type I / Gumbel distribution, Log-Pearson Type III, plotting positions: Weibull $P = m/(N+1)$).

  - Chapter 11: Rainfall-Runoff Models.

  - Chapter 14: Reservoir and Streamflow Routing.

- **Interview Relevance:** Theoretical depth for IDF curve derivation, return period estimation $T = 1/P$, and extreme flood risk.

- **Repository Usage:** `05_interview/technical/hwre/`, `05_interview/project-defense/project-defense-guide.md`.



### [SRC-SED01] Mechanics of Sediment Transportation and Alluvial Stream Problems

- **Author(s):** R. J. Garde and K. G. Ranga Raju

- **Edition:** 3rd Edition, New Age International (verified)

- **Key Sections:**

  - Chapter 3: Incipient Motion of Sediment Particles (Shields parameter $\theta_c = \frac{\tau_0}{(\gamma_s - \gamma_w)d_{50}}$, Shields diagram, critical shear stress).

  - Chapter 4: Regimes of Flow (Ripples, dunes, transition, flat bed, antidunes, chutes and pools).

  - Chapter 5 & 6: Bed Load and Suspended Load Transport (Rouse profile for suspended sediment $\frac{c}{c_a} = \left(\frac{h-y}{y}\frac{a}{h-a}\right)^z$, Einstein bed load function).

  - Chapter 10: Scour around Bridge Piers and Abutments (Lacey's regime scour depth $R = 0.473 (Q/f)^{1/3}$, local pier scour, pressure-flow deck scour).

- **Interview Relevance:** Directly backs M.Tech Thesis defense on geometry-dependent deck scour beneath submerged bridge decks.

- **Repository Usage:** `05_interview/project-defense/thesis-defense-guide.md`, `05_interview/technical/hwre/`.



---



## 3. Computational Fluid Dynamics (CFD) & Numerical Methods



### [SRC-CFD01] Computational Fluid Dynamics: The Basics with Applications

- **Author(s):** John D. Anderson, Jr.

- **Edition:** McGraw-Hill International (verified)

- **Key Sections:**

  - Chapter 2: The Governing Equations of Fluid Dynamics (Continuity, Momentum, and Energy in conservation form vs. non-conservation form, physical boundary conditions).

  - Chapter 3: Mathematical Properties of Fluid Dynamic Equations (Hyperbolic, Parabolic, and Elliptic PDEs, domain of dependence).

  - Chapter 4: Discretization Approaches (Finite difference representations, Taylor series truncation errors, forward, backward, and central differencing).

- **Interview Relevance:** Core CFD questions on hyperbolic wave equations vs. elliptic pressure Poisson equations.

- **Repository Usage:** `05_interview/technical/cfd/`, `05_interview/project-defense/thesis-defense-guide.md`.



### [SRC-CFD02] An Introduction to Computational Fluid Dynamics: The Finite Volume Method

- **Author(s):** H. K. Versteeg and W. Malalasekera

- **Edition:** 2nd Edition, Pearson Education (verified)

- **Key Sections:**

  - Chapter 2: Conservation Equations and Turbulence Modelling (Reynolds-averaged Navier-Stokes (RANS), Reynolds stresses $-\rho \overline{u'_i u'_j}$, Boussinesq eddy viscosity hypothesis, $k-\epsilon$ standard vs RNG, $k-\omega$ SST model).

  - Chapter 5: Finite Volume Method for Convection-Diffusion Problems (Upwind differencing scheme, Central differencing, QUICK, TVD schemes, Courant-Friedrichs-Lewy condition $Co = u \Delta t / \Delta x \le 1$).

  - Chapter 6: Solution Algorithms for Pressure-Velocity Coupling (SIMPLE, SIMPLER, SIMPLEC, PISO algorithms, Rhie-Chow interpolation for collocated grids).

  - Chapter 10: Mesh Generation, Boundary Conditions, and Grid Convergence Index (Roache's GCI, Richardson extrapolation).

- **Interview Relevance:** Explains OpenFOAM solver mechanics (`interFoam`, `pimpleFoam`, `twoPhaseEulerFoam`) and numerical stability.

- **Repository Usage:** `05_interview/technical/cfd/`, `05_interview/project-defense/thesis-defense-guide.md`.



### [SRC-NUM01] Numerical Methods for Engineers

- **Author(s):** Steven C. Chapra and Raymond P. Canale

- **Edition:** 7th Edition, McGraw-Hill (verified)

- **Key Sections:**

  - Chapter 6: Roots of Equations (Newton-Raphson method, convergence rate).

  - Chapter 10: LU Decomposition and Matrix Inversion.

  - Chapter 25: Runge-Kutta Methods (RK2, RK4 for initial value problems).

  - Chapter 29 & 30: Finite Difference Solutions for Elliptic and Parabolic PDEs (Crank-Nicolson scheme, Von Neumann stability analysis).

- **Interview Relevance:** Mathematical fundamentals for computational engineering, solver convergence, and condition numbers.

- **Repository Usage:** `05_interview/technical/cfd/`, `05_interview/technical/software-interview-questions.md`.



---



## 4. Soil Mechanics & Geotechnical Engineering



### [SRC-GEO01] Principles of Geotechnical Engineering

- **Author(s):** Braja M. Das and Khaled Sobhan

- **Edition:** 9th Edition, Cengage Learning (verified)

- **Key Sections:**

  - Chapter 3: Weight-Volume Relationships (Void ratio $e$, porosity $n$, degree of saturation $S$, dry and submerged unit weights).

  - Chapter 7: Permeability and Seepage (Darcy's Law, flow nets, Laplace equation for 2D seepage, piping and exit gradient $i_c = (G_s - 1)/(1+e)$).

  - Chapter 8: In Situ Stresses (Effective stress principle $\sigma' = \sigma - u$, capillary rise).

  - Chapter 11: Compressibility and Consolidation (Terzaghi 1D consolidation theory, preconsolidation pressure, compression index $C_c$, coefficient of consolidation $c_v = T_v d^2 / t$).

  - Chapter 12: Shear Strength of Soil (Mohr-Coulomb failure criterion $\tau_f = c' + \sigma' \tan \phi'$, Direct Shear test, Triaxial tests: CD, CU, UU).

- **Interview Relevance:** Foundation engineering questions, dam seepage, and soil stability in civil interviews.

- **Repository Usage:** `05_interview/technical/civil/`, `05_interview/mock-interviews/mock-tests/mock-test-geotechnical.md`.



---



## 5. Structural Engineering & Mechanics of Materials



### [SRC-STR01] Mechanics of Materials

- **Author(s):** James M. Gere and Barry J. Goodno

- **Edition:** 8th/9th Edition, Cengage Learning (verified)

- **Key Sections:**

  - Chapter 4: Shear Forces and Bending Moments (SFD and BMD relationships: $d V/dx = -w$, $d M/dx = V$).

  - Chapter 5: Stresses in Beams (Flexure formula $\sigma = -M y / I$, section modulus).

  - Chapter 6: Shear Stresses in Beams ($\tau = V Q / (I b)$).

  - Chapter 7: Analysis of Stress and Strain (Mohr's circle, principal stresses $\sigma_{1,2} = \frac{\sigma_x + \sigma_y}{2} \pm \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}$).

  - Chapter 9: Deflections of Beams (Macaulay's method, moment-area theorems, conjugate beam method).

  - Chapter 11: Columns (Euler buckling load $P_{cr} = \pi^2 E I / (K L)^2$, effective length factors).

- **Interview Relevance:** Tested universally in structural, civil general, and site engineering interviews.

- **Repository Usage:** `05_interview/technical/civil/`, `05_interview/mock-interviews/mock-tests/mock-test-structural.md`.



---



## 6. Machine Learning, Statistics & Data Analytics



### [SRC-ML01] An Introduction to Statistical Learning (with Applications in Python)

- **Author(s):** Gareth James, Daniela Witten, Trevor Hastie, Robert Tibshirani, Jonathan Taylor

- **Edition:** Springer Edition (verified, 2023)

- **Key Sections:**

  - Chapter 2: Statistical Learning (Bias-variance tradeoff, MSE).

  - Chapter 4: Classification (Logistic regression, ROC-AUC, Precision, Recall, F1-score, Confusion Matrix).

  - Chapter 5: Resampling Methods ($k$-fold Cross-Validation, Bootstrap).

  - Chapter 8: Tree-Based Methods (Decision Trees, Bagging, Random Forests, Gradient Boosting / XGBoost).

- **Interview Relevance:** Direct theoretical justification for BridgeRisk project (XGBoost, hyperparameter tuning, class imbalance handling with SMOTE vs. class weighting).

- **Repository Usage:** `05_interview/project-defense/project-defense-guide.md`, `05_interview/technical/non-core/`.



### [SRC-SHAP01] A Unified Approach to Interpreting Model Predictions

- **Author(s):** Scott M. Lundberg and Su-In Lee

- **Edition:** NeurIPS 2017 (verified)

- **Key Concepts:** Shapley values from cooperative game theory, TreeSHAP algorithm for tree ensemble explanation, local vs. global feature importance, additivity and consistency axioms.

- **Interview Relevance:** Critical defense point for BridgeRisk feature attribution and explaining high-deterioration bridge components.

- **Repository Usage:** `05_interview/project-defense/project-defense-guide.md`.



