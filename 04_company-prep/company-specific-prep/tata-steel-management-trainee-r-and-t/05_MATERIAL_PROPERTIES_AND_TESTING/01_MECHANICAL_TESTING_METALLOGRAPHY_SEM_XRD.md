# Materials Properties, Characterization & Metallography

> **Module 05: Material Properties and Testing**  
> **Target Role:** Management Trainee (R&T)  
> **Key Instruments:** Optical Microscopy, SEM, TEM, XRD, Tensile, Hardness, Charpy Impact, Fatigue  
> **Evidence Level:** Postgraduate Materials Science & Characterization `[LABORATORY BENCHMARK]`

---

## 1. Advanced Analytical & Microstructural Characterization

In the Tata Steel R&T division, research scientists deploy state-of-the-art analytical tools to correlate manufacturing process variables with microstructural features:

```
┌────────────────────────────────────────────────────────────────────────┐
│                   MICROSCOPY & CHARACTERIZATION TOOLS                  │
├───────────────────────────────────┬────────────────────────────────────┤
│ 1. Optical Microscopy (OM)        │ 2. Scanning Electron Micro. (SEM)  │
│ • Resolution: ~0.2 microns        │ • Resolution: ~1 to 5 nanometers   │
│ • Magnification: Up to 1000x      │ • Magnification: Up to 300,000x    │
│ • Contrast: Chemical etching      │ • Contrast: Secondary Electrons    │
│   (Nital: 2% HNO3 in ethanol)     │   (SE - topography), Backscattered │
│ • Features: Grain size, pearlite  │   Electrons (BSE - atomic number Z)│
│   colonies, inclusion rating      │ • Features: Fractography, EDS/EBSD │
├───────────────────────────────────┼────────────────────────────────────┤
│ 3. Transmission Electron (TEM)    │ 4. X-Ray Diffraction (XRD)         │
│ • Resolution: Sub-nanometer (<0.1)│ • Principle: Bragg's Law           │
│ • Magnification: >1,000,000x      │   (nλ = 2d sinθ)                   │
│ • Sample: Thin foil (<100 nm) by  │ • Output: Intensity vs 2θ peaks    │
│   electropolishing or FIB         │ • Features: Phase identification,  │
│ • Features: Dislocation networks, │   retained austenite quant, lattice│
│   nanoscale precipitates (NbC, VC)│   strain & residual stress         │
└───────────────────────────────────┴────────────────────────────────────┘
```

### Electron Backscatter Diffraction (EBSD):
- An SEM-based technique where a tilted crystalline specimen (70° tilt) generates electron backscatter Kikuchi patterns.
- Quantitatively maps **crystallographic grain orientation, grain boundary misorientation angles** (low-angle vs high-angle boundaries), and local plastic strain distribution (Kernel Average Misorientation — KAM).
- Vital for optimizing sheet metal drawability (Lankford $r$-value and $\{111\}$ deep-drawing texture in automotive steel sheets).

---

## 2. Mechanical Testing & Property Evaluation

### A. Uniaxial Tensile Testing (ASTM E8 / ISO 6892):
- Measures Yield Strength ($\sigma_y$ or $0.2\%$ proof stress $R_{p0.2}$), Ultimate Tensile Strength ($R_m$), Uniform Elongation ($A_g$), Total Elongation ($A$), and Reduction of Area ($Z$).
- **True Stress vs. Engineering Stress:**
  $$\sigma_{true} = \sigma_{eng} (1 + \epsilon_{eng}), \quad \epsilon_{true} = \ln(1 + \epsilon_{eng}) \quad (\text{Valid up to necking})$$
- **Hollomon's Power Law for Work Hardening:**
  $$\sigma_{true} = K \cdot \epsilon_{true}^n$$
  where $n$ is the strain hardening exponent ($n \approx 0.15 - 0.25$ for AHSS). Higher $n$-values delay necking, granting superior press formability.

### B. Impact Toughness & Ductile-to-Brittle Transition (ASTM E23):
- **Charpy V-Notch (CVN) Test:** Measures energy absorbed (Joules) during dynamic fracture at specified temperatures.
- **Ductile-to-Brittle Transition Temperature (DBTT):**
  - BCC metals (ferritic/martensitic steels) exhibit a sharp drop in impact energy as temperature decreases, shifting from ductile microvoid coalescence to brittle cleavage.
  - Nickel addition (e.g., 3.5% to 9% Ni in cryogenic steels) lowers the Peierls stress, depressing the DBTT below $-196^\circ\text{C}$ for LNG containment tanks.
