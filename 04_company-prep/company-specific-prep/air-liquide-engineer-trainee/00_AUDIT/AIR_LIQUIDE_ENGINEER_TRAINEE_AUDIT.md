# AIR LIQUIDE ENGINEER TRAINEE: AUDIT & PREPARATION ROADMAP

## 1. Baseline Repository Inspection
- **Target Folder**: `04_company-prep/company-specific-prep/air-liquide-engineer-trainee/`
- **Existing Content**: No prior Air Liquide or cryogenic engineering preparation files existed in the repository.
- **Audit Findings**:
  - Zero existing cryogenic calculations, Air Separation Unit (ASU) flowsheets, or industrial gas safety dossiers.
  - Previous civil engineering notes focused heavily on conventional structural design (IS 456, IS 800) and general hydrology, lacking the specific industrial plant engineering focus required by Air Liquide (double-walled cryogenic tank foundations, perlite insulation, dynamic compressor foundations, ASME B31.3 cryogenic piping, and SMPV / PESO regulatory frameworks).
- **Architecture Decision**: Construct a comprehensive 19-module industrial engineering placement suite tailored for the **Air Liquide Engineer Trainee** role, bridging M.Tech Civil HWRE computational and fluid mechanics competencies with cryogenic systems, plant layouts, BOQs, construction management, and process safety.

---

## 2. Technical Specialisation Pillars for Air Liquide

```mermaid
flowchart TD
    A["Air Liquide Engineer Trainee"] --> B["1. Cryogenic Engineering & Tanks"]
    A --> C["2. ASU & Gas Production"]
    A --> D["3. Civil Foundations & Dynamic Loads"]
    A --> E["4. BOQ, Layouts & Material Management"]
    A --> F["5. Construction & Commissioning"]
    A --> G["6. Process Safety & PESO/SMPV Rules"]

    B --> B1["Double-Walled Tanks, Perlite/MLI, Heat Ingress & Boil-Off"]
    C --> C1["Cryogenic Distillation, JT Effect, Reversing Exchangers"]
    D --> D1["Cryogenic Tank Mats, Anti-Frost Heave, Compressor Foundations"]
    E --> E1["Civil/Structural BOQ, P&ID Reading, Material Requisitions"]
    F --> F1["Cold Box Erection, Pressure Testing, NDT, Purging & Start-Up"]
    G --> G1["Oxygen Enrichment, Asphyxiation, PESO/SMPV, Work Permits"]
```

---

## 3. Candidate Positioning Strategy (M.Tech Civil HWRE $\rightarrow$ Industrial Gas Plant Engineer)
- **Candidate Background**:
  - B.Tech Civil Engineering (VNIT Nagpur)
  - M.Tech Civil Engineering — Hydraulics & Water Resources Engineering (IIT Kanpur)
  - Thesis: *Numerical Investigation of Geometry-Dependent Scour Beneath Submerged Bridge Decks* (CFD, OpenFOAM, Navier-Stokes, Multiphase flow, ParaView).
- **Transferable Technical Assets**:
  1. *Advanced Fluid Mechanics & Multiphase Flow*: Direct translation from open channel/multiphase scour to two-phase cryogenic boil-off gas flow, pipeline pressure drops, and pump/compressor hydraulics.
  2. *Numerical Modelling & Validation*: OpenFOAM mesh sensitivity and turbulence modeling ($k-\omega$ SST) directly transfer to CFD analysis of gas dispersion, ventilation in cylinder filling halls, and thermal gradient simulations in cryogenic foundations.
  3. *Structural & Geotechnical Competence*: Foundation engineering, reinforced concrete, dynamic machinery pads, and steel pipe rack design.
- **Identified Gaps & Dedicated Training**:
  - Cryogenic thermodynamics ($LN_2, LOX, LAr, LH_2$ properties, boiling points, latent heats).
  - Industrial gas supply models (Tonnage on-site ASUs vs Merchant bulk liquid vs Packaged gas cylinders).
  - Indian regulations: Petroleum and Explosives Safety Organisation (PESO), Static and Mobile Pressure Vessels (Unfired) Rules (SMPV), and Gas Cylinder Rules (GCR).
