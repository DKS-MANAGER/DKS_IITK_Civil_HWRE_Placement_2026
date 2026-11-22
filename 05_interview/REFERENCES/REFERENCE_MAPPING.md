# Master Reference Mapping Matrix

This matrix maps primary engineering standards, authoritative textbooks, academic lecture courses, and documentation against the core preparation modules and interview files across `05_interview/`.

---

## 1. Traceability Matrix

| Subject Domain | Key Topics | Primary Text / Code Reference | Video / Course Reference | Target Repository Files |
| :--- | :--- | :--- | :--- | :--- |
| **Open-Channel Hydraulics** | Specific energy, critical flow, GVF profile sketching, hydraulic jumps | [SRC-OCH01] Ven Te Chow<br>[SRC-OCH02] K. Subramanya | [VID-HYD02] Arup Kumar Sarma (NPTEL) | `05_interview/technical/hwre/README.md`<br>`05_interview/technical/technical-interview-bank.md`<br>`05_interview/mock-interviews/mock-tests/mock-test-water-resources.md` |
| **Fluid Mechanics** | Navier-Stokes equations, boundary layers, vortex shedding, pipe flow | [SRC-FM01] Frank M. White<br>[SRC-FM02] Cengel & Cimbala | [VID-HYD01] Suman Chakraborty (NPTEL) | `05_interview/technical/hwre/README.md`<br>`05_interview/technical/cfd/README.md`<br>`05_interview/mock-interviews/mock-tests/mock-test-hydraulics-cfd.md` |
| **Engineering Hydrology** | Unit hydrographs, flood routing (Muskingum), frequency analysis (Gumbel), IDF curves | [SRC-HYD01] K. Subramanya<br>[SRC-HYD02] Chow, Maidment, Mays<br>[STD-CWC01] CWC Guidelines | [WEB-NPTEL03] Rajesh Srivastava (NPTEL) | `05_interview/technical/hwre/README.md`<br>`05_interview/project-defense/project-defense-guide.md`<br>`05_interview/mock-interviews/mock-tests/mock-test-hydrologist.md` |
| **Bridge Hydraulics & Scour** | Regime scour, pier and abutment scour, pressure-flow bridge deck scour | [SRC-SED01] Garde & Ranga Raju<br>[STD-IRC78] IRC:78-2014<br>[STD-IRC05] IRC:5-2015 | [WEB-NPTEL04] Z. Ahmad (NPTEL) | `05_interview/project-defense/thesis-defense-guide.md`<br>`05_interview/project-defense/project-defense-guide.md`<br>`05_interview/technical/hwre/README.md` |
| **Computational Fluid Dynamics** | FVM discretization, SIMPLE/PIMPLE algorithms, Courant number, turbulence models ($k-\epsilon$, $k-\omega$ SST) | [SRC-CFD01] J. D. Anderson<br>[SRC-CFD02] Versteeg & Malalasekera<br>[DOC-OPENFOAM] OpenFOAM Guide | [VID-CFD01] K. Muralidhar (IIT Kanpur)<br>[WEB-NPTEL02] S. Chakraborty | `05_interview/technical/cfd/README.md`<br>`05_interview/project-defense/thesis-defense-guide.md`<br>`05_interview/mock-interviews/mock-tests/mock-test-hydraulics-cfd.md` |
| **Structural Engineering** | SFD/BMD, Mohr's circle, Euler column buckling, IS 456 RCC limit state design | [SRC-STR01] Gere & Goodno<br>[STD-IS456] IS 456:2000<br>[SRC-IS800] IS 800:2007 | [VID-STR01] S. P. Harsha (NPTEL) | `05_interview/technical/civil/README.md`<br>`05_interview/mock-interviews/mock-tests/mock-test-structural.md`<br>`05_interview/mock-interviews/mock-tests/mock-test-civil-general.md` |
| **Geotechnical Engineering** | Terzaghi 1D consolidation, Mohr-Coulomb shear failure, seepage & piping | [SRC-GEO01] Braja M. Das | [WEB-MIT02] MIT OCW Groundwater | `05_interview/technical/civil/README.md`<br>`05_interview/mock-interviews/mock-tests/mock-test-geotechnical.md` |
| **Machine Learning & Analytics** | XGBoost, Decision trees, bias-variance tradeoff, SHAP explainability, ROC-AUC | [SRC-ML01] James et al. (ISLP)<br>[SRC-SHAP01] Lundberg & Lee<br>[DOC-XGBOOST] DMLC Docs | [VID-ML01] Andrew Ng (Stanford) | `05_interview/project-defense/project-defense-guide.md`<br>`05_interview/technical/non-core/software-interview-guide.md`<br>`05_interview/mock-interviews/mock-tests/mock-test-data-analyst.md` |
| **Consulting & Case Analysis** | Profitability trees, market entry, operations optimization, MECE structuring | Victor Cheng (LOMS), Marc Cosentino (Case in Point) | Reputable Case Prep Frameworks | `05_interview/case-interview/case-interviews/`<br>`05_interview/case-interview/guesstimates/`<br>`05_interview/mock-interviews/mock-tests/mock-test-consulting.md` |

---

## 2. Citation Protocol Verification

Whenever answering an interviewer or writing technical documentation:
1. State the fundamental governing law (e.g., Conservation of Momentum, Navier-Stokes, Terzaghi Effective Stress).
2. Cite the standard code or authoritative manual when stating design parameters (e.g., "Under IRC:78-2014 Clause 703, Lacey's regime scour depth is computed as...").
3. Explicitly state domain assumptions before providing numerical values.

