# Role Profile & Comprehensive Analysis: Manager / Team Member – Civil

> **Target Designation:** Manager / Team Member – Civil `[PROFORMA]`  
> **Hiring Entity:** Reliance New Energy Limited (RNEL) `[PROFORMA]`  
> **Division / Sector:** Oil & Gas / Energy — New Energy Transmission Projects `[PROFORMA]`  
> **Work Locations:** Navi Mumbai (Engineering HQ - Reliance Corporate Park) / Jamnagar (Execution HQ - Green Energy Giga Complex) `[PROFORMA]`  
> **Reporting Track:** Civil & Structural Engineering Lead (Transmission Infrastructure) `[INFERENCE]`

---

## 1. Role Purpose & Strategic Mandate

The primary purpose of the **Manager / Team Member – Civil** role is to provide end-to-end civil and structural engineering support for high-voltage and extra-high-voltage (EHV/UHV) power transmission projects, specifically including transmission tower analysis, conductor profiling, and foundation engineering up to **765 kV** `[PROFORMA]` `[JD]`.

### Strategic Role Context within Reliance New Energy
Reliance is constructing the **Dhirubhai Ambani Green Energy Giga Complex** at Jamnagar, Gujarat—a 5,000-acre integrated manufacturing and generation mega-project encompassing solar PV giga-factories, green hydrogen electrolysers, energy storage battery gigafactories, and fuel cells `[OFFICIAL]`. To evacuate multi-gigawatt green energy and connect captive renewable generation in Khavda / Kutch to the Jamnagar industrial complex and the National Grid (Central Transmission Utility - CTU), RNEL requires dedicated 220 kV, 400 kV, and 765 kV overhead transmission line corridors `[INFERENCE]`. 

This is **not** a generic civil building construction or refinery pipe-rack job; it is a specialized **Overhead Line (OHL) Structural Engineering** role `[JD]`.

---

## 2. Granular Breakdown of JD Responsibilities

The job description specifies six core responsibilities `[JD]`. Below is the complete engineering analysis of each:

```
┌────────────────────────────────────────────────────────────────────────┐
│                   SIX CORE RESPONSIBILITIES (JD)                       │
├────────────────────────────────────────────────────────────────────────┤
│ 1. Tower Type Selection, Member Sizing & Optimization                  │
│    -> Self-supporting lattice towers, angle sections, slenderness checks│
│ 2. Sag-Tension, Wind/Seismic Loading & Conductor Clearance Checks     │
│    -> Catenary mechanics, wind blowout, CEA ground clearances           │
│ 3. Structural Modelling (PLS-CADD, PLS-TOWER, STAAD.Pro)               │
│    -> Space truss modeling, non-linear angle checks, reaction extraction│
│ 4. Foundation Design (Pad, Raft, Pile) from Geotechnical Reports       │
│    -> Pad-chimney uplift (frustum of earth), pile groups in marine clay│
│ 5. BOQ, BBS, Material Take-Offs & Vendor Submission Review             │
│    -> Concrete/steel volume estimation, bar bending schedules, MTC review│
│ 6. Compliance with IS 802, IS 5613, IS 456, IS 800 & CEA Guidelines    │
│    -> Statutory clearance, permissible stresses, load combinations      │
└────────────────────────────────────────────────────────────────────────┘
```

### Responsibility 1: Tower Type Selection, Member Sizing & Optimization `[JD]`
- **Technical Demands:** Understanding lattice tower structural typologies:
  - Suspension towers (Tangent / Type A, line deviation $0^\circ - 2^\circ$).
  - Light tension/angle towers (Type B, line deviation $2^\circ - 15^\circ$ or $30^\circ$).
  - Heavy tension/angle towers (Type C, line deviation $15^\circ - 30^\circ$ or $60^\circ$).
  - Dead-end / Terminal towers (Type D, line deviation up to $60^\circ$ or terminal substation termination).
  - Special towers (River crossings, railway/highway multi-circuit crossings).
- **Member Sizing:** Sizing hot-rolled equal angle sections (ISA per IS 2062) for tower legs, diagonal bracings, redundant members, and cross-arms according to **IS 802 (Part 1/Sec 2)**.
- **Optimization:** Minimizing total structural steel tonnage per kilometer while respecting slenderness limits ($\lambda \le 120$ for legs, $\le 200$ for primary web bracing, $\le 250$ for redundant bracing) and fabrication/erection constraints.

### Responsibility 2: Sag-Tension, Loading & Conductor Clearance Checks `[JD]`
- **Sag-Tension Analysis:** Evaluating conductor tension and parabolic/catenary sag under varying ambient temperatures (minimum ambient $-5^\circ	ext{C}$ to maximum conductor operating temperature $+75^\circ	ext{C}$ / $+85^\circ	ext{C}$ for ACSR, $+150^\circ	ext{C}$ for HTLS) and transverse wind pressures.
- **Loading Assessment:** Applying IS 802 reliability-based design wind speeds ($V_b = 39 - 50	ext{ m/s}$ in Gujarat wind zones), conductor drag, insulator wind, broken-wire conditions (transverse, vertical, and longitudinal torsional forces).
- **Clearance Verification:** Ensuring strict compliance with **CEA Safety Regulations (Reg. 58/60/61)** for vertical ground clearance ($8.84	ext{ m}$ for 400 kV, $15.5	ext{ m}$ for 765 kV) and phase-to-phase / phase-to-tower electrical clearance under wind swing/blowout.

### Responsibility 3: Structural Modelling via PLS-CADD, PLS-TOWER & STAAD.Pro `[JD]`
- **PLS-CADD:** Line alignment, LiDAR ground profile integration, automatic structure spotting, ruling span determination, stringing tension charts, and ground clearance envelope verification.
- **PLS-TOWER:** 3D space-truss structural modeling, angle section assignment, member connection eccentricity modeling, non-linear analysis, member utilization ratio checks, and bolt shear/bearing evaluation per IS 802 / ASCE 10.
- **STAAD.Pro:** General 3D space-frame analysis, specialized auxiliary structures (gantry towers, substation equipment supports, crossing portal frames), extract node reaction envelopes ($P_{uplift}, P_{compression}, V_{transverse}, V_{longitudinal}$) for foundation design.

### Responsibility 4: Foundation Design (Pad, Raft, Pile) `[JD]`
- **Geotechnical Interpretation:** Extracting soil stratification, corrected SPT $N$-values, cohesion $c$, angle of internal friction $\phi$, groundwater elevation, and soil aggressiveness (sulfates/chlorides) from geotechnical investigation reports.
- **Foundation Types:**
  - *Pad & Chimney (Isolated Footing):* Standard self-supporting leg foundation with undercut or stepped pyramid pad and slender chimney enclosing the tower stub angle.
  - *Raft Foundations:* Continuous reinforced concrete mat for weak compressible soils or swampy marine approaches.
  - *Pile Foundations:* Bored cast-in-situ reinforced concrete piles (single or 2-to-4 pile groups with pile cap) for soft coastal marine clay deposits (common in Jamnagar / Gulf of Kutch).
- **Design Checks:** Permissible bearing capacity, uplift resistance via the inverted frustum of earth pyramid method (IS 4091), factor of safety against overturning ($FS \ge 1.5 - 2.0$), and sliding stability.

### Responsibility 5: BOQ, BBS, Material Take-Offs & Vendor Review `[JD]`
- **BOQ Preparation:** Accurate measurement of earthwork excavation, PCC mud mat, RCC foundation volume, structural steel tower tonnage, foundation bolts, stub angles, grounding conductor, and backfill per IS 1200.
- **Bar Bending Schedule (BBS):** Detailing reinforcement cutting lengths, hook allowances, bend deductions, and lap lengths for foundation pads, chimneys, and pile caps per SP 34 and IS 2502.
- **Vendor Review:** Technical review of fabricator tower shop drawings, member schedules, Mill Test Certificates (MTCs), galvanization test reports (coating thickness $\ge 86\ \mu	ext{m}$ per IS 4759), and non-conformance reports (NCRs).

### Responsibility 6: Compliance with IS 802, 5613, 456, 800 & CEA Guidelines `[JD]`
- **Statutory Rigor:** Ensuring all calculations, tower clearances, and foundation stability checks adhere strictly to mandatory Indian Standards and regulatory mandates issued by the Central Electricity Authority (CEA).

---

## 3. Organizational Interface & Stakeholder Map

In this role, the civil/structural engineer acts as the technical bridge across multiple disciplines:

```
                      ┌─────────────────────────────────┐
                      │   Electrical & Power Systems    │
                      │  - Conductor selection (ACSR/HTLS)
                      │  - Substation entry alignments  │
                      └───────────────┬─────────────────┘
                                      │
                                      ▼
┌──────────────────────┐   ┌──────────────────────┐   ┌──────────────────────┐
│  Geotechnical & Soil │   │  RNEL Civil/Struct   │   │ Survey & GIS Teams   │
│  - Soil borehole logs│◄─►│   Engineer (This     │◄─►│ - LiDAR route survey │
│  - Pile load tests   │   │       Role)          │   │ - PLS-CADD profiles  │
└──────────────────────┘   └──────────┬───────────┘   └──────────────────────┘
                                      │
                                      ▼
                      ┌─────────────────────────────────┐
                      │ EPC Contractors & Fabricators   │
                      │  - Tower fabrication shops      │
                      │  - Foundation casting & BBS     │
                      └─────────────────────────────────┘
```

---

## 4. Key Performance Indicators (KPIs) in the Role

1. **Weight Optimization:** Achieving structural steel weight reduction ($2\% - 5\%$ per tower) through efficient bracing topology without violating IS 802 allowable stress/slenderness limits.
2. **Clearance Zero-Violation:** Ensuring 100% compliance with CEA electrical and ground clearance mandates across all span profiles under maximum operating temperature and maximum wind blowout.
3. **Foundation Cost Efficiency:** Selecting optimal foundation typology (pad-chimney vs pile) matched to borehole profiles, avoiding costly over-design while ensuring strict safety factors against uplift ($FS \ge 1.5$).
4. **Drawing & Vendor Review Turnaround:** Reviewing and auditing vendor structural shop detail drawings and BBS submissions within agreed project turnaround times (e.g., 5 to 7 working days) with zero technical errors.
