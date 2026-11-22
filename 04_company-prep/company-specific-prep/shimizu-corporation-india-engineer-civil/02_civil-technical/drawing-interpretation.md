# Technical Guide: Drawing Interpretation & Document Control
## Reading GFC Drawings, Bar Bending Schedules, MEP Coordination & RFIs

[![Module](https://img.shields.io/badge/Module-Drawing%20Interpretation-blue.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/02_civil-technical/drawing-interpretation.md)
[![Standards](https://img.shields.io/badge/Standards-IS%20962%20%7C%20SP%2034-orange.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/11_resources/indian-standards.md)
[![JD Link](https://img.shields.io/badge/JD%20Responsibility-1%20%26%2013-green.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/01_company-and-role/jd-to-preparation-matrix.md)

---

## 1. Classification of Engineering Drawings on Industrial Projects

On a Shimizu industrial factory site, drawings are categorized by function and discipline:

```
+----------------------------------------------------------------------------------------------------+
|                               DRAWING CLASSIFICATION & DISCIPLINE MATRIX                           |
+----------------------------------------------------------------------------------------------------+
|  ARCHITECTURAL (ARC)      STRUCTURAL (STR)        CIVIL & EXTERNAL (CIV)   MEP & PROCESS (MEP)     |
|  - General Arrangement    - Foundation Layout     - Site Grading / Earth   - Trench Layouts        |
|  - Floor Plans & Elevations- Column Pedestals     - Stormwater Drainage    - Cable Trays           |
|  - Finishes & Wall Details- Structural Steel (PEB)- Internal Road Pavement - Piping Penetrations   |
|  - Fire Exit Routes       - Rebar BBS Schedules   - Substation / ETP Civil - Equipment Connections |
+----------------------------------------------------------------------------------------------------+
```

### Drawing Status Lifecycle: Tender -> GFC -> Shop -> As-Built
1. **Tender Drawings:** Initial scheme drawings issued for bidding; not approved for construction.
2. **Good For Construction (GFC):** Formally stamped, signed, and issued by Shimizu Design / Consultant with a specific revision number (e.g., Rev R0, R1). **Only GFC drawings can be used on site.**
3. **Shop Drawings:** Detailed fabrication/installation drawings produced by specialized subcontractors (e.g., rebar cutting lists, structural steel connection details, PEB anchor bolt templates). Must be approved by Shimizu before fabrication.
4. **As-Built Drawings:** Final drawings reflecting the exact constructed geometry, including approved site deviations and redline revisions, handed over to the client for plant operations.

---

## 2. Grids, Levels, Benchmarks & Tolerances

### Grid Lines & Coordinates
- Industrial plants rely on an orthogonal Cartesian grid system: **Numeric Grids** along one axis (1, 2, 3...) and **Alphabetic Grids** along the perpendicular axis (A, B, C...).
- Structural columns and machine foundation centerlines are referenced by grid intersections (e.g., `Column C4` or `Equipment Base B2-C3`).
- **Site Origin / Survey Benchmark (TBM):** A permanent concrete benchmark pillar established on site tied to the National Survey GTS (Great Trigonometrical Survey) datum or a project-specific arbitrary Reduced Level (RL, e.g., RL +100.000 m).

### Level Hierarchy
- **Existing Ground Level (EGL):** Natural terrain level before excavation.
- **Formation Ground Level (FGL):** Leveled subgrade surface after cut-and-fill.
- **Top of Concrete (TOC) / Top of Sub-base (TOS):** Elevation of the structural concrete raft, footing, or grade slab sub-base.
- **Finished Floor Level (FFL):** The final operational walking surface after applying dry-shake hardeners, screeds, or epoxy coatings.
- **Invert Level (IL):** The lowest inside bottom surface of a pipe, drain, or culvert.

---

## 3. Bar Bending Schedules (BBS) & Rebar Extraction

A **Bar Bending Schedule (BBS)** is an organized list detailing bar mark, bar diameter, shape of bending, cut length, number of bars, total length, and weight according to **IS 2502** and **SP 34**.

```
+----------------------------------------------------------------------------------------------------+
|                               STANDARD BBS CUTTING LENGTH EQUATIONS                                |
+----------------------------------------------------------------------------------------------------+
| Straight Bar:             L = L_span - 2 * cover + 2 * (anchorage length)                          |
| L-Shaped Footing Bar:      L = (L_footing - 2 * cover) + 2 * (h_footing - 2 * cover) - 2 * (2 * d)  |
| Rectangular Stirrup:      L = 2 * (A + B) + 24 * d_stirrup - 3 * (2 * d) - 2 * (3 * d)             |
| Hook Bend Deduction:      45 deg = 1d | 90 deg = 2d | 135 deg = 3d | 180 deg = 4d                  |
| Nominal Unit Weight:      w = d^2 / 162.2  (kg per linear meter, d in mm)                          |
+----------------------------------------------------------------------------------------------------+
```

### Step-by-Step BBS Calculation Exercise
**Problem:** An isolated foundation footing has dimensions $3000 \times 2000 \times 600$ mm. Clear concrete cover is 50 mm. The bottom reinforcement consists of:
- Longer direction ($X$): 16 mm diameter TMT bars @ 150 mm c/c.
- Shorter direction ($Y$): 12 mm diameter TMT bars @ 150 mm c/c.
- Each bar has a $90^\circ$ vertical leg extending up to 300 mm at both ends.

**Calculations:**
1. **Longer Bar (16 mm $\phi$):**
   - Horizontal length = $3000 - 2 \times 50 = 2900$ mm.
   - Vertical legs = $2 \times 300 = 600$ mm.
   - Bend deduction for two $90^\circ$ bends = $2 \times (2 \times 16) = 64$ mm.
   - Cutting Length = $2900 + 600 - 64 = 3436$ mm = **3.436 m**.
   - Spacing = 150 mm. Width to cover = $2000 - 2 \times 50 = 1900$ mm.
   - Number of bars = $(1900 / 150) + 1 = 12.67 + 1 = 14$ bars.
   - Total length = $14 \times 3.436 = 48.10$ m.
   - Unit weight ($16^2 / 162.2$) = $1.578$ kg/m.
   - Total weight = $48.10 \times 1.578 =$ **75.90 kg**.

2. **Shorter Bar (12 mm $\phi$):**
   - Horizontal length = $2000 - 2 \times 50 = 1900$ mm.
   - Vertical legs = $2 \times 300 = 600$ mm.
   - Bend deduction for two $90^\circ$ bends = $2 \times (2 \times 12) = 48$ mm.
   - Cutting Length = $1900 + 600 - 48 = 2452$ mm = **2.452 m**.
   - Spacing = 150 mm. Length to cover = $3000 - 2 \times 50 = 2900$ mm.
   - Number of bars = $(2900 / 150) + 1 = 19.33 + 1 = 21$ bars.
   - Total length = $21 \times 2.452 = 51.49$ m.
   - Unit weight ($12^2 / 162.2$) = $0.888$ kg/m.
   - Total weight = $51.49 \times 0.888 =$ **45.72 kg**.

---

## 4. MEP Coordination & Clash Detection

On industrial plant sites, civil drawings cannot be read in isolation. The Site Civil Engineer must cross-reference civil foundation plans with:
- **Underground Drainage & Sewerage:** Pipe invert levels clashing with footing depths.
- **Electrical Trench & Earthing Pits:** Copper earthing conductors embedded within the foundation raft.
- **Process Piping Penetrations:** Sleeves passing through grade beams or retaining walls (must be cast-in-place with puddle flanges to prevent water ingress).
- **Equipment Anchor Bolts:** Pockets clashing with top reinforcement mats.

### The Request for Information (RFI) Workflow
When a drawing ambiguity, missing dimension, or inter-service clash is detected, the Site Engineer must **never assume or modify the design locally**. A formal RFI must be issued:

```
+----------------------------------------------------------------------------------------------------+
|                                    STANDARD RFI WORKFLOW                                           |
+----------------------------------------------------------------------------------------------------+
| 1. Discrepancy Identified -> Redline sketch prepared on current GFC drawing                        |
| 2. RFI Form Drafted       -> State issue, drawing ref, grid location, proposed technical solution  |
| 3. Impact Highlighted     -> State schedule / cost consequence if not resolved within 48 hours     |
| 4. Formal Submission      -> Transmitted to Shimizu Design Head / Project Consultant               |
| 5. Engineering Response   -> Written design clarification or revised GFC drawing received          |
| 6. Site Implementation    -> Transmitted to subcontractor; old drawing stamped 'SUPERSEDED'        |
+----------------------------------------------------------------------------------------------------+
```

---

## 5. Practical Site Execution Drawing Exercises `[PRACTICE]`

### Exercise 2: Drawing Discrepancy & Missing Information Identification (RFI Drafting)

**Scenario:** During pre-pour review of GFC Drawing `STR-FDN-012-R01` (Equipment Raft Pit at Grid C2-C3):
1. **Discrepancy 1:** The structural foundation plan indicates Top of Concrete (TOC) at $+98.200$ m, while the Architectural Factory Section `ARC-SEC-004-R02` indicates Finished Floor Level (FFL) at $+98.500$ m with a 150 mm slab, leaving an unexplained 150 mm elevation gap.
2. **Discrepancy 2:** Mechanical Vendor General Arrangement Drawing `MEC-PUMP-001` specifies 8 Nos. M36 anchor bolts on a $1200 \times 800$ mm bolt pitch, but the civil GFC structural drawing omits the anchor bolt sleeve blockout dimensions and rebar trimming details around the bolt cluster.
3. **Missing Information:** The drawing indicates an underground 300 mm dia HDPE stormwater line passing beneath the pit, but does not state the pipe Invert Level (IL) or whether a concrete encasement is required.

**Action Taken by Site Engineer:**
- Halt shuttering finalization around the anchor bolt zone.
- Issue formal **RFI No. SCI-RFI-CIV-021** to Design Engineering:
  - *Query:* Clarify foundation TOC elevation, furnish anchor bolt sleeve detail with trimmer bars, and confirm stormwater pipe invert level relative to PCC blinding bed.
  - *Proposed Solution:* Maintain TOC at $+98.350$ m to receive 150 mm floor screed; provide $100 \text{ mm} \phi$ PVC sleeves around anchor bolts with $2 \times 16 \text{ mm} \phi$ trimmer bars; route HDPE drain 400 mm clear below PCC with 150 mm M15 concrete encasement.
  - *Schedule Impact:* Requires reply within 48 hours to avoid holding up the scheduled 100 m³ night pour.

---

### Exercise 3: Complete Quantity Extraction from Foundation GFC Drawing

**Problem:** A reinforced concrete machine foundation footing at Grid B3 has drawing dimensions:
- Plan dimensions: $4.00 \text{ m} \times 3.00 \text{ m}$.
- Thickness: $0.80 \text{ m}$.
- Natural Ground Level (NGL): $+100.000$ m; Top of Footing (TOC): $+99.200$ m.
- Bottom of Footing: $+98.400$ m.
- PCC Blinding: 100 mm thick M15 extending 100 mm beyond footing perimeter on all 4 sides.
- Working space for shuttering: 300 mm clearance on all sides from edge of PCC.
- Side slopes of excavation: 1:1 batter in sandy gravel.

**Quantity Takeoff Calculations (IS 1200):**
1. **Excavation Depth ($H$):**
   - Bottom of PCC = $+98.400 - 0.100 = +98.300$ m.
   - Total Excavation Depth $H = 100.000 - 98.300 = \mathbf{1.70 \text{ m}}$.
2. **PCC Dimensions:**
   - Length = $4.00 + 2 \times 0.10 = 4.20$ m; Width = $3.00 + 2 \times 0.10 = 3.20$ m.
   - PCC Area = $4.20 \times 3.20 = 13.44 \text{ m}²$.
   - **PCC Volume:** $13.44 \times 0.10 = \mathbf{1.344 \text{ m}³}$.
3. **Excavation Pit Bottom Dimensions (including 300 mm working space):**
   - Bottom Length $L_b = 4.20 + 2 \times 0.30 = 4.80$ m.
   - Bottom Width $W_b = 3.20 + 2 \times 0.30 = 3.80$ m.
   - Bottom Area $A_b = 4.80 \times 3.80 = 18.24 \text{ m}²$.
4. **Excavation Pit Top Dimensions (with 1:1 slope, $H = 1.70$ m):**
   - Top Length $L_t = 4.80 + 2 \times 1.70 = 8.20$ m.
   - Top Width $W_t = 3.80 + 2 \times 1.70 = 7.20$ m.
   - Top Area $A_t = 8.20 \times 7.20 = 59.04 \text{ m}²$.
   - Mid Area $A_m = \left(\frac{4.80 + 8.20}{2}\right) \times \left(\frac{3.80 + 7.20}{2}\right) = 6.50 \times 5.50 = 35.75 \text{ m}²$.
5. **Total Excavation Volume (Prismoidal Formula):**
   $$V_{exc} = \frac{1.70}{6} [18.24 + 4(35.75) + 59.04] = 0.2833 \times [18.24 + 143.00 + 59.04] = 0.2833 \times 220.28 = \mathbf{62.41 \text{ m}³}$$
6. **RCC Footing Concrete Volume:**
   $$V_{rcc} = 4.00 \times 3.00 \times 0.80 = \mathbf{9.60 \text{ m}³}$$
7. **Shuttering Formwork Area (Vertical Perimeter):**
   $$\text{Area} = 2 \times (4.00 + 3.00) \times 0.80 = 14.0 \times 0.80 = \mathbf{11.20 \text{ m}²}$$
8. **Net Backfill Volume:**
   $$V_{backfill} = V_{exc} - (V_{pcc} + V_{rcc}) = 62.41 - (1.344 + 9.60) = 62.41 - 10.944 = \mathbf{51.47 \text{ m}³}$$

---

### Exercise 4: Preparing a Site Execution Checklist from GFC Drawing

When handed GFC Drawing `STR-FDN-012-R01`, the candidate must prepare a site execution verification sheet:

```
+----------------------------------------------------------------------------------------------------+
|                             DRAWING-TO-SITE EXECUTION ACTION CHECKLIST                             |
+----------------------------------------------------------------------------------------------------+
| 1. Grid & Benchmark:    Verify master grid B & 3 intersection and survey benchmark pillar RL.      |
| 2. Soil Bearing Strata: Verify founding depth (+98.300 m) reaches compact gravelly strata.        |
| 3. Dewatering Sump:     Locate sump pit outside PCC perimeter at northwest corner.                 |
| 4. Shuttering Line:     Offset chalk lines snapped on PCC blinding; check squareness via 3-4-5 rule|
| 5. Rebar Mat:           Verify 20mm bottom steel @ 125 c/c; check 50mm cover blocks tied to mesh.  |
| 6. Anchor Sleeves:      Fasten 8 Nos. M36 anchor sleeves to independent rigid steel jig.            |
| 7. Embedded Conduits:   Inspect 2 Nos. 100mm PVC electrical sleeves; cap and tape ends tightly.    |
| 8. Pour Joint Permit:   Execute joint inspection with Client QA/QC on Pour Card before dispatch.   |
+----------------------------------------------------------------------------------------------------+
```

