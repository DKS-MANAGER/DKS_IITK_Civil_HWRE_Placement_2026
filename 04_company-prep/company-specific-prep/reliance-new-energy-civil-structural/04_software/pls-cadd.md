# PLS-CADD: Overhead Line Design, Terrain & Spotting Workflow

> **Scope:** Architecture, mathematical principles, LiDAR/terrain integration, structure spotting, and clearance envelope verification in PLS-CADD `[OFFICIAL]` `[PLS-MANUAL]`.

---

## 1. Overview and Engineering Role of PLS-CADD

**PLS-CADD (Power Line Systems — Computer-Aided Design and Drafting)** is the global industry-standard software package for overhead power line design. 

In the Reliance New Energy transmission team, PLS-CADD connects geospatial survey data with structural and electrical line parameters:
- Integrates terrain data (LiDAR point clouds, total station surveys, photogrammetry, digital elevation models).
- Generates 3D corridor terrain surfaces and 2D longitudinal alignment profiles.
- Models conductor and shieldwire mechanical properties (catenary sag-tension).
- Conducts automatic or interactive **Structure Spotting** to optimize tower locations and heights.
- Validates 3D ground clearances, side clearances, and crossing envelopes against statutory CEA rules.
- Generates stringing sag-tension tables, tower spotting schedules, and plan-and-profile sheets.

```
                         PLS-CADD SYSTEM ARCHITECTURE
                                       │
         ┌─────────────────────────────┼─────────────────────────────┐
         ▼                             ▼                             ▼
   Terrain Data                 Conductor Data               Structure Library
   - LiDAR .LAS/.XYZ            - Wire file (.wir)           - Method 1: Allowable Spans
   - TIN Surface                - Stress-strain, creep       - Method 4: Full FEA Towers
   - Survey features            - Thermal limits             - From PLS-TOWER (.tow)
         │                             │                             │
         └─────────────────────────────┼─────────────────────────────┘
                                       ▼
                          Interactive Line Spotting
                                       │
         ┌─────────────────────────────┴─────────────────────────────┐
         ▼                                                           ▼
   Clearance Envelope Checks                                  Deliverables
   - Ground clearance at Max Temp                             - Plan & Profile Sheets
   - Wind blowout side clearance                              - Tower Staking Table
   - Obstacle crossings (Roads/Rail)                          - Stringing Sag Charts
```

---

## 2. Structure Modeling Methods in PLS-CADD

PLS-CADD models transmission structures using four escalating levels of sophistication:
1. **Method 1 (Basic / Allowable Spans):** Structure modeled simply by height, allowable wind span ($L_w$), and allowable weight span ($L_v$). Quick for preliminary cost estimates.
2. **Method 2 (Allowable Span Interaction Diagrams):** Accounts for interaction between horizontal and vertical spans ($L_w$ vs $L_v$).
3. **Method 3 (Allowable Bending Moment / Pole FEA):** Used for wood, steel, or concrete tubular poles.
4. **Method 4 (Full Finite Element Tower Integration — The Gold Standard):** Links directly to a completed 3D lattice tower model created in **PLS-TOWER** (`.tow` file). Under every line loading condition (wind, temperature, broken wire), PLS-CADD applies actual conductor forces to the `.tow` model and runs full non-linear finite element structural analysis to confirm 100% member utilization compliance!

---

## 3. Step-by-Step PLS-CADD Line Design Workflow

```
[Step 1] Project Initialization & Criteria Definition
         - Define line voltage (400 kV / 765 kV)
         - Set weather cases (Max Temp, High Wind, Everyday, Broken Wire)
         - Specify CEA statutory clearances (Reg. 58/60/61)
            │
            ▼
[Step 2] Terrain Model Generation
         - Import LiDAR .LAS point cloud or Survey .XYZ points
         - Filter ground points, classify vegetation and road/railway centerlines
         - Generate Triangulated Irregular Network (TIN) digital terrain surface
            │
            ▼
[Step 3] Conductor & Wire File Setup
         - Import ACSR Moose / Bersimis .wir file
         - Input elastic modulus (E), coefficient of thermal expansion, creep curves
         - Set maximum tension limits (% UTS: 22% Everyday, 35% Cold Wind)
            │
            ▼
[Step 4] Structure Library Integration
         - Load standardized RNEL tower families (Type A, B, C, D)
         - Include standard leg and body extensions (+3m, +6m, +9m)
            │
            ▼
[Step 5] Structure Spotting (Manual or Automatic)
         - Run automatic spotting algorithm minimizing total structure cost
         - Adjust spots interactively for property boundaries, roads, water bodies
         - Check weight span to wind span ratios (Lv / Lw)
            │
            ▼
[Step 6] Clearance Envelope Verification
         - Run 3D clearance check at Max Operating Temperature (75°C / 85°C / 150°C)
         - Check dynamic wind blowout swing envelope along the entire right-of-way
            │
            ▼
[Step 7] Engineering Deliverables Generation
         - Export Tower Staking List (Coordinates, chainage, tower type, extensions)
         - Export Sag-Tension stringing charts for site erection teams
```
