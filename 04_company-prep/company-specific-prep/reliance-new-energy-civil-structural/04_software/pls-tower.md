# PLS-TOWER: Structural Modelling & Non-Linear Analysis of Lattice Towers

> **Scope:** Geometry definition, angle section libraries, bolt connection modelling, non-linear member buckling checks, and code verification in PLS-TOWER `[OFFICIAL]` `[PLS-MANUAL]`.

---

## 1. Overview and Purpose of PLS-TOWER

**PLS-TOWER** (Power Line Systems — TOWER) is a specialized 3D finite element structural analysis program developed specifically for transmission line lattice steel towers.

Unlike general structural analysis software (such as STAAD.Pro or SAP2000), PLS-TOWER is purpose-built to incorporate:
- Actual angle member cross-sections (equal and unequal hot-rolled angles).
- Joint connection eccentricities inherent in bolting one angle leg to another.
- Automated code-compliant member capacity checks under **IS 802 (India)**, **ASCE 10-15 (USA)**, and **BS 8100 (UK)**.
- First-order and second-order non-linear P-Delta analysis.
- Detailed bolt shear, bearing, and edge distance evaluation.

---

## 2. Structural Modeling Workflow in PLS-TOWER

```
[1] Define Tower Joints (Nodes)
    - Specify X, Y, Z coordinates for base, waist, body, cross-arms, and earthwire peak.
    - Symmetrical copy features accelerate 4-legged tower generation.
       │
       ▼
[2] Define Members (Connectivity & Section Assignment)
    - Assign start joint, end joint, and steel angle section (e.g., ISA 150x150x12).
    - Designate member function: Leg, Primary Bracing, Redundant Bracing, Diaphragm.
       │
       ▼
[3] Connection & Unbraced Length Specification
    - Select connection type: Single bolted, double bolted, or gusseted.
    - Specify unbraced lengths (Lx, Ly, Lz) and minor principal axis (Lv).
    - Input number of bolts, bolt diameter, and hole diameter.
       │
       ▼
[4] Apply Loading Cases (Direct Loads or from PLS-CADD)
    - Input nodal forces at cross-arm tips and peaks:
      * Fx (Transverse Wind / Line Angle)
      * Fy (Longitudinal Tension / Broken Wire)
      * Fz (Vertical Dead Load)
       │
       ▼
[5] Execute Finite Element Analysis
    - Non-linear geometry analysis capturing tower sway and second-order P-Delta moments.
       │
       ▼
[6] Review Member Utilization & Failure Diagnostics
    - Filter members by stress ratio (Utilization Ratio = Force / Capacity).
    - Identify overstressed members (Ratio > 1.0) and underutilized members (Ratio < 0.4).
    - Optimize member sections and bolt counts iteratively.
```

---

## 3. How PLS-TOWER Handles Member Capacity (IS 802 Checks)

In PLS-TOWER, when the **IS 802** design code option is selected:
- The software automatically computes the slenderness ratio $\lambda = L/r$ using the correct governing axis:
  - For leg members: checks $r_x, r_y$ and $r_v$.
  - For single angle web diagonals connected by one leg: automatically uses minor axis $r_v$ and applies the eccentricity reduction factors mandated by IS 802 (Part 1/Sec 2).
- It compares the calculated axial compression force $P$ against allowable capacity $P_{cap} = F_{cd} \cdot A_g$.
- Evaluates bolt shear capacity, plate bearing capacity, and tear-out distance at every connection joint.
