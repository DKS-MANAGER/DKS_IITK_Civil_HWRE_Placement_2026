# Technical Guide: Geotechnical Engineering & Foundation Construction
## Soil Mechanics, Compaction, Isolated/Raft Footings, Piling & Dewatering

[![Module](https://img.shields.io/badge/Module-Geotechnical%20Engineering-blue.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/02_civil-technical/geotechnical-and-foundations.md)
[![Standards](https://img.shields.io/badge/Standards-IS%202720%20%7C%20IS%201904%20%7C%20IS%202911-orange.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/11_resources/indian-standards.md)
[![JD Link](https://img.shields.io/badge/JD%20Responsibility-3%20%26%204-green.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/01_company-and-role/jd-to-preparation-matrix.md)

---

## 1. Soil Compaction Mechanics (IS 2720 Part 7 & 8)

Soil compaction is the mechanical densification of soil by expelling air voids.

```
+----------------------------------------------------------------------------------------------------+
|                                    SOIL COMPACTION ESSENTIALS                                      |
+----------------------------------------------------------------------------------------------------+
| Optimum Moisture Content (OMC):  Moisture content at which soil attains Maximum Dry Density (MDD)   |
| Standard Proctor Test:           2.6 kg rammer, 310 mm drop, 3 layers, 25 blows/layer               |
| Modified Proctor Test:           4.9 kg rammer, 450 mm drop, 5 layers, 25 blows/layer (heavy duty)  |
| Field Density Test Methods:      1. Core Cutter Method (fine-grained soils, clay)                   |
|                                  2. Sand Replacement Method (coarse gravelly soils, base courses)   |
| Field Compaction Target:         Minimum 95% of laboratory MDD (98% for machine foundation subgrade)|
+----------------------------------------------------------------------------------------------------+
```

### Core Cutter Method Calculation (IS 2720 Part 29)
$$\text{Bulk Density } \rho = \frac{W_2 - W_1}{V_c}$$
$$\text{Dry Density } \rho_d = \frac{\rho}{1 + w}$$
$$\text{Relative Compaction } (\%) = \left(\frac{\rho_d}{\text{MDD}}\right) \times 100$$
*(where $W_1$ is cutter weight, $W_2$ is cutter + wet soil weight, $V_c$ is internal volume of cutter, $w$ is moisture content).*

---

## 2. Safe Bearing Capacity (SBC) & Settlement Limits (IS 1904)

Safe Bearing Capacity ($q_{safe}$) is derived from ultimate bearing capacity ($q_u$) divided by a Factor of Safety (typically $FOS = 2.5$ to $3.0$):
$$q_{safe} = \frac{q_{net,ult}}{FOS} + \gamma \cdot D_f$$

### Permissible Total & Differential Settlements (IS 1904)
- **Isolated Footings on Sand:** Maximum settlement = $50$ mm; Differential settlement = $0.0015 L$ ($1/666$).
- **Raft Foundations on Sand:** Maximum settlement = $75$ mm; Differential settlement = $0.002 L$ ($1/500$).
- **Machine Foundations on Soil:** Stringent permissible settlement: typically $\le 10-12$ mm, with zero tolerance for tilt.

---

## 3. Foundation Types in Factory & Plant Construction

```
+----------------------------------------------------------------------------------------------------+
|                                INDUSTRIAL FOUNDATION TYPOLOGIES                                    |
+----------------------------------------------------------------------------------------------------+
| 1. ISOLATED FOOTINGS:      Used for structural PEB columns carrying vertical & wind loads         |
| 2. COMBINED FOOTINGS:      Used where boundary lines or close column centers force shared pads      |
| 3. RAFT / MAT FOUNDATION:  Thick reinforced slab distributing heavy loads over variable subgrade   |
| 4. PILE FOUNDATIONS:       Bored cast-in-situ piles (IS 2911) socketed in hard rock for heavy loads|
| 5. BLOCK FOUNDATIONS:      Mass concrete blocks designed for reciprocating/rotary machinery        |
+----------------------------------------------------------------------------------------------------+
```

---

## 4. Excavation Safety & Groundwater Dewatering

### Excavation Stability (BOCW Central Rules 1998)
- Any excavation exceeding **$1.5$ m depth** must either:
  1. Be battered back to the soil's natural angle of repose (minimum 1:1 slope in ordinary soil).
  2. Be supported by an engineered shoring, sheet piling, or soldier-pile strutting system.
- Spoil heaps and heavy machinery must be kept back at least **$1.5$ m** (or half the trench depth) from the excavation crest.

### Groundwater Control / Dewatering Systems
- **Open Sump Pumping:** Sump pits dug below trench bed with submerged electric pumps. Suitable for clean gravels and shallow excavations.
- **Wellpoint Systems:** Perforated header pipes driven around the pit perimeter connected to a continuous vacuum pump. Essential for lowering water tables in sandy silts without boiling or piping.
