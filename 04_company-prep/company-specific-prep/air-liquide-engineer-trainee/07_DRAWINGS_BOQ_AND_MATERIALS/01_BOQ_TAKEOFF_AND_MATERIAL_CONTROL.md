# DRAWINGS, BILL OF QUANTITIES (BOQ) & MATERIAL MANAGEMENT

## 1. Engineering Drawings Interpretation & Field Reading
An Air Liquide Engineer Trainee must possess flawless proficiency in interpreting multi-disciplinary industrial engineering drawings:

| Drawing Type | Primary Information Extracted | Trainee Cross-Check Responsibilities |
|---|---|---|
| **Plot Plan / General Arrangement (GA)** | Overall site layout, property lines, road networks, building locations, crane access zones. | Verify PESO statutory separation distances between LOX/LN2 tanks, fencelines, and electrical control rooms. |
| **Equipment Layout Drawings** | Exact 3D coordinates ($X, Y, Z$) and elevations of cryogenic tanks, vaporizers, pumps, manifolds. | Verify maintenance access corridors, crane hook clearance for compressor overhauls, and tanker turning radius. |
| **Civil Foundation Drawings** | Concrete dimensions, rebar schedules, embedment plates, anchor bolt center-to-center coordinates. | Verify anchor bolt sleeve projection, projection height, and clash avoidance with heavy bottom reinforcement. |
| **Piping Isometrics (Isos)** | 3D single-line piping schematic with coordinates, pipe lengths, weld joints, valve tags, and slope. | Generate piping quantity take-offs, weld-inch counts for NDT budgeting, and verify thermal expansion loop offsets. |
| **Piping & Instrumentation Diagram (P&ID)** | Process flow, line sizes, design pressures/temperatures, valve types, interlocks, instruments. | Cross-check that every isolated liquid piping segment includes a Thermal Relief Valve (TRV). |

---

## 2. Worked BOQ Quantity Take-Off: Industrial Cryogenic Storage Tank Foundation

### Problem Statement:
Prepare a comprehensive Civil & Structural Bill of Quantities (BOQ) for the construction of a reinforced concrete foundation supporting a $50\text{ m}^3$ vertical vacuum-insulated cryogenic liquid nitrogen tank.
- Foundation Type: Elevated Reinforced Concrete Circular Raft on short circular pedestals.
- Circular Raft Diameter: $D = 6.0\text{ m}$, Thickness: $T = 0.60\text{ m}$.
- Lean Concrete / PCC ($1:4:8$) Bed: $75\text{ mm}$ thick, extending $150\text{ mm}$ beyond raft perimeter.
- Tank Support Pedestals: 4 Nos., Diameter: $d = 0.60\text{ m}$, Height: $h = 0.80\text{ m}$.
- Soil Excavation: Depth below finished ground level $H_{\text{exc}} = 1.50\text{ m}$, pit size $7.0\text{ m} \times 7.0\text{ m}$.
- Reinforcement Steel Ratio: Raft slab: $85\text{ kg/m}^3$; Pedestals: $120\text{ kg/m}^3$.

### Step-by-Step Quantity Take-Off & Rate Analysis:

```mermaid
flowchart TD
    A["Excavation (Earthwork in Foundation)"] --> B["PCC Base (Lean Concrete M10)"]
    B --> C["RCC Circular Raft (M35 Grade Concrete)"]
    C --> D["RC Support Pedestals (4 Nos)"]
    D --> E["Structural Anchor Bolts (Grade 8.8 High Strength)"]
```

#### 1. Earthwork Excavation:
$$V_{\text{exc}} = 7.0\text{ m} \times 7.0\text{ m} \times 1.5\text{ m} = 73.50\text{ m}^3$$

#### 2. Plain Cement Concrete (PCC) Sub-Base:
- Diameter of PCC: $D_{\text{PCC}} = D_{\text{raft}} + 2 \times 0.15\text{ m} = 6.30\text{ m}$.
- Area of PCC: $A_{\text{PCC}} = \frac{\pi}{4} \times (6.30)^2 = 31.17\text{ m}^2$.
- Volume of PCC ($0.075\text{ m}$ thick):
  $$V_{\text{PCC}} = 31.17 \times 0.075 = 2.34\text{ m}^3$$

#### 3. Reinforced Cement Concrete (RCC - Grade M35):
- Raft Slab Volume:
  $$V_{\text{raft}} = \frac{\pi}{4} \times (6.0)^2 \times 0.60 = 28.27 \times 0.60 = 16.96\text{ m}^3$$
- Pedestals Volume (4 Nos):
  $$V_{\text{ped}} = 4 \times \left[\frac{\pi}{4} \times (0.60)^2 \times 0.80\right] = 4 \times [0.2827 \times 0.80] = 0.90\text{ m}^3$$
- Total RCC Volume:
  $$V_{\text{RCC, total}} = 16.96 + 0.90 = 17.86\text{ m}^3$$

#### 4. Reinforcement Steel (Fe 500 TMT Rebar):
- Steel in Raft: $W_{\text{raft}} = 16.96\text{ m}^3 \times 85\text{ kg/m}^3 = 1,441.6\text{ kg} = 1.442\text{ MT}$.
- Steel in Pedestals: $W_{\text{ped}} = 0.90\text{ m}^3 \times 120\text{ kg/m}^3 = 108.0\text{ kg} = 0.108\text{ MT}$.
- Total TMT Steel:
  $$W_{\text{steel}} = 1.442 + 0.108 = 1.55\text{ Metric Tonnes}$$

#### 5. Formwork / Shuttering Area:
- Perimeter of Raft Slab: $P_{\text{raft}} = \pi \times 6.0\text{ m} = 18.85\text{ m}$.
  $$\text{Area}_{\text{form, raft}} = 18.85 \times 0.60 = 11.31\text{ m}^2$$
- Perimeter of 4 Pedestals: $4 \times (\pi \times 0.60) = 7.54\text{ m}$.
  $$\text{Area}_{\text{form, ped}} = 7.54 \times 0.80 = 6.03\text{ m}^2$$
- Total Formwork Area:
  $$\text{Area}_{\text{formwork}} = 11.31 + 6.03 = 17.34\text{ m}^2$$

---

### Master Industrial BOQ Summary Table:

| Item No. | Description of Work | Unit | Quantity | Unit Rate (₹) | Total Amount (₹) |
|---|---|---|---|---|---|
| **1.0** | Earthwork excavation in ordinary soil including dressing, shoring, and disposal up to 50m. | $\text{m}^3$ | $73.50$ | $350.00$ | $25,725.00$ |
| **2.0** | Providing & laying Plain Cement Concrete (PCC) 1:4:8 nominal mix using 20mm graded stone aggregate. | $\text{m}^3$ | $2.34$ | $5,500.00$ | $12,870.00$ |
| **3.0** | Providing & laying Design Mix Reinforced Cement Concrete (RCC) M35 grade in raft slab & pedestals. | $\text{m}^3$ | $17.86$ | $8,500.00$ | $1,51,810.00$ |
| **4.0** | Supplying, cutting, bending, and placing Thermo-Mechanically Treated (TMT) Fe 500 steel reinforcement. | $\text{kg}$ | $1,550.00$ | $85.00$ | $1,31,750.00$ |
| **5.0** | Providing & erecting marine-ply/steel shuttering including prop supports, scaffolding, and striking. | $\text{m}^2$ | $17.34$ | $650.00$ | $11,271.00$ |
| **6.0** | Providing & embedding Grade 8.8 Galvanized Anchor Bolts ($M30 \times 750\text{ mm}$) with templates. | Nos. | $16$ | $1,800.00$ | $28,800.00$ |
| **Total** | **Base Civil & Structural Foundation Sub-Total** | | | | **₹3,62,226.00** |

---

## 3. Material Management & Traceability in Cryogenic Projects
- **Mill Test Certificates (MTC / EN 10204 3.1)**:
  - All austenitic stainless steel plates, pipes, and fittings must be backed by Type 3.1 certificates confirming chemical composition ($C \le 0.03\%$ for 304L to prevent sensitization) and Charpy impact energy at $-196^\circ\text{C}$ ($\ge 27\text{ Joules}$).
- **Material Inward Inspection (Goods Receipt)**:
  - Check dimensions against ASME B16.9 (fittings) and ASME B36.19M (stainless pipe).
  - Positive Material Identification (PMI) using handheld X-ray fluorescence (XRF) spectroscopy to prevent carbon steel / stainless steel mix-ups on site.
- **Oxygen Cleanliness Preservation**:
  - Piping intended for oxygen service must be certified degreased, chemically pickled, solvent-cleaned per ASTM G93, and sealed with plastic end-caps. Any oil or hydrocarbon ingress inside oxygen piping results in catastrophic flash fire during start-up.
