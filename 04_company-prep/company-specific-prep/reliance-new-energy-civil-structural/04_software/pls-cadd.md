# PLS-CADD: Line Engineering, Digital Terrain Modeling & Optimization Workflows

> **Scope:** Practical engineering workflows for overhead transmission line design in Power Line Systems - Computer Aided Design and Drafting (PLS-CADD), LiDAR terrain ingestion, criteria file formulation, structure spotting optimization, and clearance verification `[STANDARD]` `[OFFICIAL]`.

---

## 1. Learning Objectives
- Formulate the mathematical foundation of PLS-CADD terrain TIN (Triangulated Irregular Network) interpolation.
- Structure a compliant Criteria File defining weather cases, cable tension limits, and electrical clearances per IS 802 and CEA standards.
- Execute automated structure spotting optimization using dynamic programming algorithms.
- Perform 3D clearance envelope auditing across terrain features, road crossings, and vegetation.

---

## 2. Engineering Fundamentals
PLS-CADD is the global industry standard for overhead power line design. It integrates 3D terrain modeling, non-linear cable mechanics, structural loading, and automated drafting into a unified engineering environment:
1. **Coordinate Systems & Survey Data:** Imports LiDAR point clouds, airborne photogrammetry, or total station PNEZD ($Point, Northing, Easting, Elevation, Description$) data.
2. **Mathematical Engine:** Solves exact 3D non-linear catenary cable mechanics, accounting for finite-element insulator swing, strain bus deflection, and unequal span interaction.
3. **Automated Spotting:** Employs cost-minimization optimization algorithms to determine the most economical structure locations, heights, and classifications along a surveyed corridor.

```
PLS-CADD WORKFLOW ARCHITECTURE:
 [Raw Survey / LiDAR Point Cloud] ──► [Feature Code Table] ──► [TIN Terrain Model]
                                                                        │
 [Conductor Library (.wir)] ─────┐                                      ▼
 [Structure Models (.toe / .don)] ┼──► [Criteria File (.cri)] ──► [Alignment & Profile]
                                 │      (Weather cases, IS 802)         │
                                 │                                      ▼
                                 └──────────────────────────────► [Structure Spotting]
                                                                        │
                                                                        ▼
                                                         [3D Clearance & Load Auditing]
```

---

## 3. Physical Interpretation
In traditional 2D manual drafting, engineers used transparent celluloid "sag templates" to spot towers on paper profile sheets. This method ignored cross-slopes, 3D insulator blowout, and dynamic span interaction:
- PLS-CADD models the conductor in full 3D space.
- As ambient wind swings the conductor laterally, PLS-CADD checks clearance not just vertically beneath the centerline, but across the entire 3D swept surface of the swing envelope relative to the triangulated terrain surface (TIN).

---

## 4. Governing Formulations in PLS-CADD

### A. Triangulated Irregular Network (TIN) Interpolation
Terrain is represented as a set of non-overlapping contiguous triangles formed by Delaunay triangulation. For any arbitrary coordinate $(x, y)$, the ground elevation $z$ is interpolated from the plane of the enclosing triangle:
$$z(x, y) = z_1 + \frac{\partial z}{\partial x}(x - x_1) + \frac{\partial z}{\partial y}(y - y_1)$$
where $(x_1, y_1, z_1)$ is a triangle vertex, and gradient slopes are computed from the triangle surface normal vector.

### B. Finite Element Catenary Cable Mechanics
Rather than simple 2D parabolic equations, PLS-CADD models each cable span using exact hyperbolic catenary elements or non-linear multi-element cable formulations. For a cable element between nodes $A$ and $B$:
$$\mathbf{F}_{cable} = \mathbf{K}_{tangent}(\mathbf{u}) \cdot \mathbf{u} + \mathbf{F}_0$$
where $\mathbf{K}_{tangent}$ is the geometrically non-linear stiffness matrix updated iteratively using the Newton-Raphson method until nodal force equilibrium is satisfied.

### C. Automated Structure Spotting Optimization Objective Function
PLS-CADD minimizes total line construction cost $J$:
$$\min J = \sum_{i=1}^{N_{towers}} \left[C_{structure}(T_i, H_i) + C_{found}(S_i, T_i) + C_{access}(L_i)\right]$$
Subject to non-negotiable structural and electrical constraints:
1. Ground Clearance: $z_{conductor}(x) - z_{terrain}(x) \ge C_{statutory} \quad \forall x \in [0, L_{route}]$
2. Wind Blowout Clearance: Distance to Right-of-Way boundary $\ge C_{electrical}$
3. Structural Loading: Wind Span $S_w \le S_{w,allowable}$ and Weight Span $S_{v,min} \le S_v \le S_{v,max}$
4. Insulator Swing: $\theta_{swing} \le \theta_{allowable}$

---

## 5. Criteria File Setup (.cri) per Indian Standards

A compliant criteria file for an Indian EHV project ($400\text{ kV}$ line) establishes:
1. **Weather Cases (IS 802 Part 1 / Sec 1):**
   - **Case 1 (Everyday Condition):** $32^{\circ}\text{C}$, Zero Wind, Initial Tension $\le 35\%$ UTS.
   - **Case 2 (Minimum Temperature):** $0^{\circ}\text{C}$, Zero Wind (Checks cold uplift and maximum tension).
   - **Case 3 (Maximum Wind - Reliability Case):** $32^{\circ}\text{C}$, Full Design Wind Pressure ($P_d = 0.6 V_d^2$), Safety Factor $\ge 2.0$.
   - **Case 4 (Maximum Operating Temperature):** $85^{\circ}\text{C}$ (for ACSR) or $150^{\circ}\text{C}$ (for HTLS), Zero Wind (Governs statutory ground clearance).
2. **Clearance Envelopes (CEA Reg. 58):**
   - Ground (Open country): $8.84\text{ m}$ (Utility specifies $9.50\text{ m}$ with buffer).
   - National Highway Crossing: $12.00\text{ m}$.
   - Railway Track Top: $17.90\text{ m}$.

---

## 6. Structure Spotting Methodology
1. **Establish Route Alignment:** Define PI (Point of Intersection) deflection angles from ground survey.
2. **Assign Available Structure Families:** Input tower models (.toe files or method 1 allowable span trees for Types A, B, C, D) with permissible leg extensions ($-3\text{ m}$ to $+9\text{ m}$).
3. **Execute Optimum Spotting Engine:** Run the dynamic programming algorithm to automatically place towers.
4. **Manual Spotting Refinement:** Inspect critical crossings (railways, rivers, EHV lines) and lock required tension towers (Types B/C/D).
5. **Verify Weight Span Matrix:** Generate the Structure Summary Report. Audit every suspension tower for negative weight spans under cold conditions ($0^{\circ}\text{C}$).

---

## 7. Numerical Verification: Allowable Span Utilization Check

### Problem Statement
A PLS-CADD run spots a standard $400\text{ kV}$ Type A suspension tower at Station $12+450$.  
The tower specification has allowable structural capacities:
- Maximum Permissible Wind Span: $S_{w,allow} = 420\text{ m}$
- Maximum Permissible Weight Span: $S_{v,max} = 600\text{ m}$
- Minimum Permissible Weight Span: $S_{v,min} = 150\text{ m}$ (to prevent insulator swing flashover)

**Actual Spans from PLS-CADD Profile:**
- Back span length: $L_1 = 380\text{ m}$, Ahead span length: $L_2 = 410\text{ m}$
- Back lowest sag point distance: $x_1 = 175\text{ m}$, Ahead lowest sag point distance: $x_2 = 230\text{ m}$
- At minimum temperature ($0^{\circ}\text{C}$), due to hillside terrain, back lowest sag point shifts to $x_1' = 60\text{ m}$, ahead to $x_2' = 85\text{ m}$.

**Evaluate:**
1. Check Wind Span compliance.
2. Check Maximum Weight Span compliance at $32^{\circ}\text{C}$.
3. Check Minimum Weight Span compliance at $0^{\circ}\text{C}$ (cold uplift check).

### Step-by-Step Solution

#### Step 1: Check Wind Span
$$S_w = \frac{L_1 + L_2}{2} = \frac{380 + 410}{2} = \frac{790}{2} = 395.0\text{ m}$$
- Utilization:
  $$\text{Utilization} = \frac{395.0}{420.0} = 94.05\% \le 100\% \quad (\mathbf{SAFE})$$

#### Step 2: Check Maximum Weight Span ($32^{\circ}\text{C}$)
$$S_v = x_1 + x_2 = 175.0\text{ m} + 230.0\text{ m} = 405.0\text{ m}$$
- Utilization:
  $$\text{Utilization} = \frac{405.0}{600.0} = 67.5\% \le 100\% \quad (\mathbf{SAFE})$$

#### Step 3: Check Minimum Weight Span at $0^{\circ}\text{C}$
$$S_{v,cold} = x_1' + x_2' = 60.0\text{ m} + 85.0\text{ m} = 145.0\text{ m}$$
- Check against limit:
  $$S_{v,cold} = 145.0\text{ m} < S_{v,min} = 150.0\text{ m} \implies \mathbf{VIOLATION!}$$
- **Engineering Diagnosis:** Under cold winter conditions, insufficient vertical conductor weight exists to stabilize the suspension insulator string against transverse wind swing. The string will exceed permissible swing angles, threatening electrical flashover to the cross-arm body.
- **Remedial Action:**
  1. Add $100\text{ kg}$ counterweights to the suspension string in PLS-CADD.
  2. Or shift the tower location $15\text{ m}$ ahead to increase weight span.

---

## 8. Common Errors and Misconceptions
- **Error:** Relying solely on automatic structure spotting without manual engineering review.
  *Correction:* Optimization algorithms do not recognize unmappable site constraints (e.g., local waterlogged patches, underground pipelines, boundary disputes). Spotting must always be validated against geotechnical reports.
- **Error:** Spotting towers using final creep sag instead of checking initial sag for clearance over crossings during construction.

---

## 9. Interview Questions & Postgraduate Answers

### Q1: In PLS-CADD, what is the difference between Method 1 (Allowable Span Tree) and Method 4 (Finite Element TOWER Link) structure modeling?
**Answer:**
- **Method 1 (Allowable Span Model):** Treats the tower as a simplified structural black box defined purely by allowable wind and weight span limits ($S_w, S_v$). It assumes standard span combinations. It cannot verify individual member stresses or non-standard loading cases.
- **Method 4 (Integrated PLS-TOWER Link):** Models the complete 3D structural lattice framework. When PLS-CADD runs a weather case, it extracts actual 3D conductor tension vectors and transfers them directly into the PLS-TOWER finite element engine. The software analyzes every single steel member and bolted connection, outputting actual percentage utilization ratios ($<100\%$) per IS 802 / ASCE 10. Method 4 is essential for complex angle towers, long spans, and line uprating projects.

---

## 10. Revision Summary
- PLS-CADD integrates 3D LiDAR TIN models with non-linear catenary mechanics.
- Criteria files define weather cases, tension limits, and CEA statutory clearances.
- Structure spotting balances structural span limits ($S_w, S_v$) against terrain clearance.
- Cold weather shifts weight spans, creating insulator swing violation risks.
