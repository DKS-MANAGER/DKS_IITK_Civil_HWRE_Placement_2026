# Reference Library: Online Educational Resources & Lecture Repositories

This document catalogues open educational resources, institutional portals, and course notes from NPTEL, MIT OpenCourseWare, and IIT faculties supporting placement preparation.

---

## 1. NPTEL / SWAYAM Technical Courses

### [WEB-NPTEL01] Advanced Fluid Mechanics
- **Institution:** IIT Kharagpur
- **Faculty:** Prof. Suman Chakraborty
- **Platform:** NPTEL (National Programme on Technology Enhanced Learning)
- **URL:** https://nptel.ac.in/courses/112105269
- **Core Topics:** Navier-Stokes equations derivation, boundary layer theory, turbulent shear flows, vorticity dynamics.
- **Repository Usage:** `05_interview/technical/hwre/`, `05_interview/technical/cfd/`.

### [WEB-NPTEL02] Computational Fluid Dynamics
- **Institution:** IIT Madras / IIT Kanpur
- **Faculty:** Prof. Suman Chakraborty / Prof. K. Muralidhar
- **Platform:** NPTEL
- **URL:** https://nptel.ac.in/courses/112105045
- **Core Topics:** Finite volume discretization on structured/unstructured grids, SIMPLE algorithm, convergence criteria, turbulence modeling.
- **Repository Usage:** `05_interview/technical/cfd/`, `05_interview/project-defense/thesis-defense-guide.md`.

### [WEB-NPTEL03] Water Resources Engineering
- **Institution:** IIT Kharagpur
- **Faculty:** Prof. Rajesh Srivastava / Prof. B. S. Murty
- **Platform:** NPTEL
- **URL:** https://nptel.ac.in/courses/105105110
- **Core Topics:** Unsteady open-channel flow, Saint-Venant equations, flood routing, groundwater flow equation.
- **Repository Usage:** `05_interview/technical/hwre/`.

### [WEB-NPTEL04] River Engineering
- **Institution:** IIT Roorkee
- **Faculty:** Prof. Z. Ahmad
- **Platform:** NPTEL
- **URL:** https://nptel.ac.in/courses/105107059
- **Core Topics:** Sediment transport mechanisms, bedforms, local scour around hydraulic structures, bridge deck submergence effects, river training structures.
- **Repository Usage:** `05_interview/project-defense/thesis-defense-guide.md`, `05_interview/technical/hwre/`.

---

## 2. MIT OpenCourseWare (OCW)

### [WEB-MIT01] Fluid Dynamics (Course 2.25)
- **Institution:** Massachusetts Institute of Technology
- **Platform:** MIT OpenCourseWare
- **URL:** https://ocw.mit.edu/courses/2-25-advanced-fluid-mechanics-fall-2013/
- **Core Topics:** Viscous flows, boundary layer separation, turbulent boundary layer velocity profiles (law of the wall).
- **Repository Usage:** `05_interview/technical/hwre/`, `05_interview/technical/cfd/`.

### [WEB-MIT02] Groundwater Hydrology (Course 1.72)
- **Institution:** Massachusetts Institute of Technology
- **Platform:** MIT OpenCourseWare
- **URL:** https://ocw.mit.edu/courses/1-72-groundwater-hydrology-fall-2005/
- **Core Topics:** Darcy's Law, aquifer properties, Dupuit-Forchheimer approximation, Theis and Cooper-Jacob well drawdown equations.
- **Repository Usage:** `05_interview/technical/hwre/`.

---

## 3. Official Software Documentation & Developer Manuals

### [DOC-OPENFOAM] OpenFOAM Official User & Programmer Guides
- **Issuing Organization:** The OpenFOAM Foundation / ESI OpenCFD
- **URL:** https://www.openfoam.com/documentation/user-guide
- **Key Modules:**
  - `fvSchemes`: Discretization schemes (linear, upwind, limitedLinear, vanLeer).
  - `fvSolution`: Linear equation solvers (PCG, PBiCGStab, GAMG), relaxation factors, tolerance convergence criteria.
  - `interFoam` / `multiphaseEulerFoam`: Volume of Fluid (VOF) phase-fraction equation, compression velocity term $\mathbf{u}_r$, surface tension force.
  - `snappyHexMesh`: Background block mesh refinement, surface snapping, castellated mesh, layer addition.
- **Repository Usage:** `05_interview/project-defense/thesis-defense-guide.md`, `05_interview/technical/cfd/`.

### [DOC-PARAVIEW] ParaView User Guide & Visualization Pipeline
- **Issuing Organization:** Kitware Inc.
- **URL:** https://www.paraview.org/documentation/
- **Key Capabilities:** VTK data pipeline, Slice, Clip, Stream Tracer, Calculator filter for Q-criterion/vorticity $\mathbf{\omega} = \nabla \times \mathbf{u}$, Temporal Statistics, surface integral calculation for bed shear stress $\tau_b = \mu (\partial u / \partial y)_{wall}$.
- **Repository Usage:** `05_interview/project-defense/thesis-defense-guide.md`, `05_interview/technical/cfd/`.

### [DOC-XGBOOST] XGBoost Documentation & Algorithm Details
- **Issuing Organization:** Distributed Machine Learning Community (DMLC)
- **URL:** https://xgboost.readthedocs.io/
- **Key Concepts:** Second-order Taylor approximation of loss function, objective function $\mathcal{L}^{(t)} = \sum [g_i f_t(x_i) + \frac{1}{2} h_i f_t^2(x_i)] + \Omega(f_t)$, tree pruning via gain metric, `scale_pos_weight` for imbalanced classification.
- **Repository Usage:** `05_interview/project-defense/project-defense-guide.md`.

