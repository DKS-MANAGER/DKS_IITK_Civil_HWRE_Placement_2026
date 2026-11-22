# STAAD.Pro: Space Frame Analysis, Auxiliaries & Foundation Interface

> **Scope:** General finite element space truss/frame modelling, load combinations, reaction extraction, and substation/gantry design in STAAD.Pro `[TEXTBOOK]`.

---

## 1. Role of STAAD.Pro in Transmission Line Projects

While PLS-TOWER is specialized for standard lattice transmission towers, **STAAD.Pro (Bentley Systems)** is universally employed in transmission infrastructure for:
1. **Substation Terminal Gantries & Portal Towers:** Heavy 3D rigid/latticed steel frames supporting line terminations and switchgear equipment.
2. **Special Crossing Towers:** Non-standard river-crossing portal towers, highway overpass frames, and pipe-rack interfaces.
3. **Foundation Interface Analysis:** Extracting envelope nodal reactions ($F_x, F_y, F_z, M_x, M_y, M_z$) at base supports to export into foundation design packages (STAAD Foundation Advanced or custom Excel/Python calculation sheets).
4. **Independent Engineering Validation:** Third-party verification of PLS-TOWER results using a classic stiffness matrix FEA solver.

---

## 2. Modeling Transmission Towers in STAAD.Pro

### Key Modeling Principles & Coordinate System
- **Global Coordinate Convention in STAAD.Pro:**
  - **Y-axis:** Vertical (Elevation / Gravity). Positive Y points upwards; negative Y represents downward gravity dead load.
  - **X-axis:** Transverse horizontal axis (normal to line axis).
  - **Z-axis:** Longitudinal horizontal axis (parallel to line run / line tension direction).
- **Truss Specification (`MEMBER TRUSS`):** In a true lattice tower, members should be designated with the `MEMBER TRUSS` command, releasing rotational degrees of freedom ($M_x, M_y, M_z$) at joints to reflect pin-ended behavior and eliminate artificial secondary bending moments.
- **Section Definition:** Hot-rolled equal angles modeled using the standard Indian Section Database (IS 808 / IS 2062).
- **Support Boundary Conditions:** Tower base nodes modeled as `PINNED` supports (resisting $F_x, F_y, F_z$ with zero moment resistance) to match standard pad-chimney footing behavior.

```
                  STAAD.Pro Support Reaction Extraction
                            Base Joint Node 1
                                   │
                 ┌─────────────────┼─────────────────┐
                 ▼                 ▼                 ▼
          Vertical Force    Horizontal Shear   Horizontal Shear
          FY (Compression    FX (Transverse)    FZ (Longitudinal)
          or Uplift)               │                 │
                 │                 └────────┬────────┘
                 │                          ▼
                 │                 Resultant Base Shear
                 ▼                 H = sqrt(FX^2 + FZ^2)
        Foundation Uplift /
        Bearing Sizing (IS 4091)
```

---

## 3. Sample STAAD.Pro Input Script (Educational Model)

```staad
STAAD SPACE
START JOB INFORMATION
ENGINEER DATE 22-NOV-26
JOB NAME TRANSMISSION TOWER SIMPLIFIED MODEL
END JOB INFORMATION
INPUT WIDTH 79
UNIT METER KN
JOINT COORDINATES
1 -4.0 0.0 -4.0; 2 4.0 0.0 -4.0; 3 4.0 0.0 4.0; 4 -4.0 0.0 4.0
5 -2.0 15.0 -2.0; 6 2.0 15.0 -2.0; 7 2.0 15.0 2.0; 8 -2.0 15.0 2.0
9 0.0 30.0 0.0
MEMBER INCIDENCES
1 1 5; 2 2 6; 3 3 7; 4 4 8; 5 5 9; 6 6 9; 7 7 9; 8 8 9
9 1 6; 10 2 5; 11 2 7; 12 3 6; 13 3 8; 14 4 7; 15 4 5; 16 1 8
MEMBER PROPERTY INDIAN
1 TO 8 TABLE ST ISA150X150X12
9 TO 16 TABLE ST ISA90X90X8
CONSTANTS
MATERIAL STEEL ALL
MEMBER TRUSS
1 TO 16
SUPPORTS
1 TO 4 PINNED
LOAD 1 LOADTYPE None TITLE TRANSVERSE WIND + DEAD LOAD
JOINT LOAD
9 FX 45.0 FY -35.0
LOAD 2 LOADTYPE None TITLE BROKEN WIRE LONGITUDINAL + TRANSVERSE + DEAD
JOINT LOAD
9 FZ 50.0 FX 22.5 FY -35.0
PERFORM ANALYSIS
LOAD LIST 1 2
PRINT SUPPORT REACTIONS
FINISH
```
