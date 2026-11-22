# Comparative Matrix: PLS-CADD vs. PLS-TOWER vs. STAAD.Pro

> **Scope:** Technical benchmarking, operational trade-offs, input/output structures, and engineering checks across PLS-CADD, PLS-TOWER, and STAAD.Pro `[TEXTBOOK]` `[JD]`.

---

## 1. Master Technical Comparison Matrix

| Technical Dimension | PLS-CADD | PLS-TOWER | STAAD.Pro |
|---|---|---|---|
| **Primary Engineering Purpose** | Full transmission line design, route profile, structure spotting, clearance checks. | Detailed finite element analysis and member sizing of lattice steel towers. | General 3D space frame/truss FEA, substation gantries, aux civil structures. |
| **Typical Input Data** | LiDAR terrain surveys (.LAS), wire parameters (.wir), structure models (.tow / .str). | Joint 3D coordinates, angle sections (ISA), connection types, bolt diameters, load trees. | Node coordinates, member incidences, standard steel sections, general FEA loads. |
| **Output Deliverables** | Plan & profile sheets, staking tables, stringing charts, ground clearance profiles. | Member utilization ratios, deformed shape, bolt shear/bearing checks, weight breakdown. | Joint reactions ($F_x, F_y, F_z, M$), member forces (axial, shear, moment), steel design. |
| **Angle Member Non-Linearity** | Evaluates overall line tension non-linearity (catenary). | Direct implementation of IS 802 / ASCE 10 single-angle eccentric buckling. | Limited. Treats angles as standard concentric frame/truss elements unless customized. |
| **Applicability to Foundation Design** | Exports tower load trees at base joints. | Generates envelope leg reactions ($P_{uplift}, P_{comp}, V_{resultant}$). | Directly exports base reaction envelopes to foundation design modules. |
| **Code Specialization** | Line clearance rules (CEA, NESC, IEC). | Transmission tower steel codes (IS 802, ASCE 10-15, BS 8100, IEC 60826). | General structural building codes (IS 800, AISC 360, Eurocode 3). |

---

## 2. Interoperability & Combined Project Workflow

On major high-voltage transmission projects at Reliance New Energy, these software tools operate in a closed-loop engineering workflow:

```
                          SURVEY & GIS DATA
                          (LiDAR / Photogrammetry)
                                     │
                                     ▼
                            [1] PLS-CADD
                            - Ground profile modeling
                            - Catenary sag-tension
                            - Optimum tower spotting
                                     │
                 ┌───────────────────┴───────────────────┐
                 │ Conductor Loads &                      │ Tower Spotting &
                 │ Wind Vectors                           │ Heights
                 ▼                                        ▼
          [2] PLS-TOWER                             [3] STAAD.Pro
          - 3D Lattice FEA                          - Substation Gantries
          - Angle buckling (IS 802)                 - River crossing portals
          - Steel weight optimization               - Auxiliary civil frames
                 │                                        │
                 └───────────────────┬────────────────────┘
                                     │
                                     ▼
                          [4] Foundation Engineering
                          - Base Reactions (Uplift / Compression / Shear)
                          - Pad & Chimney / Pile Design (IS 4091 / IS 2911)
```

---

## 3. Mandatory Engineering Sanity Checks

Software results must **never** be accepted blindly without engineering validation:
1. **Global Equilibrium Check:** Sum of all vertical applied loads (tower self-weight + conductor weight spans) must equal the sum of vertical reactions at the four base supports ($\sum F_z = 0$) within $0.5\%$.
2. **Overturning Moment Equilibrium:** Total transverse wind shear multiplied by effective centroid height must match the leg push-pull couple ($\sum M_{transverse} = 0$).
3. **Instability & Free Node Detection:** Verify zero zero-energy mechanisms, disconnected diagonal nodes, or unconstrained degrees of freedom.
