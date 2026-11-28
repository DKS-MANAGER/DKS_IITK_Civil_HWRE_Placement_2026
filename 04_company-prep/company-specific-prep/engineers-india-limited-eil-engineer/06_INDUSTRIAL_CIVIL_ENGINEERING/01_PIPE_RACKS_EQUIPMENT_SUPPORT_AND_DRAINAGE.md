# Industrial Civil Engineering: Pipe Racks, Equipment Supports & Drainage

> **Module 06: Industrial Civil Engineering**  
> **Target Role:** Engineer (Civil / Structural / Industrial Infrastructure)  
> **Relevance:** Practical layout, foundation detailing, equipment pedestals, and refinery drainage networks  
> **Evidence Level:** Verified Industrial Practice `[OFFICIALLY VERIFIED / EIL SPECIFICATIONS]`

---

## 1. Equipment Pedestal & Anchor Bolt Design

In chemical process plants, equipment is elevated above grade on reinforced concrete pedestals for piping clearance, operational ergonomics, and corrosion protection.

```
       Vertical Pressure Vessel / Column Baseplate
       ════════════════════════════════════════════
       ░░░░░░░░░ Non-Shrink Cementitious Grout (25-50 mm)
       ┌──────────────────────────────────────────┐
       │                                          │
       │    Reinforced Concrete Pedestal (M35)    │
       │  (Minimum 150 mm edge distance to bolt)  │
       │                                          │
       ├──────────────────────────────────────────┤
       │                                          │
       │     Combined / Isolated Footing Slab     │
       │                                          │
       └──────────────────────────────────────────┘
```

### A. Critical Design Considerations:
1. **Clear Edge Distance:** Minimum clear distance from the center of any anchor bolt to the outer edge of the concrete pedestal must be at least **$100\text{ mm}$ to $150\text{ mm}$** or $4 \times d_{bolt}$, whichever is greater, to prevent edge breakout failure under shear and tension.
2. **Anchor Bolt Materials:** Conforming to IS 1367 (Grade 4.6 or 8.8) or ASTM A36 / ASTM A193 Gr. B7. Bolts feature heavy-duty hex nuts, anchor plates, or hook sleeves embedded into the footing.
3. **Grouting:** Non-shrink high-strength cementitious grout (compressive strength $\ge 50\text{ MPa}$ at 28 days) or epoxy grout (for reciprocating dynamic machinery requiring superior vibration absorption) placed between the concrete pedestal and steel baseplate with thickness between $25\text{ mm}$ and $50\text{ mm}$.
4. **Pedestal Reinforcement:** Minimum vertical reinforcement of $0.8\%$ of gross cross-sectional area with closely spaced ties/stirrups ($\phi \ge 10\text{ mm}$ @ $100\text{ mm}$ c/c) to confine the concrete core against burst forces exerted by anchor bolt tension.

---

## 2. Storage Tank Foundations (API 650 & EIL Standard Specifications)

Large atmospheric storage tanks storing crude oil or petroleum products impose massive uniform vertical loads over large surface areas:

### A. Concrete Ring Wall Foundation:
- **Geometry:** An annular reinforced concrete wall ($300 - 500\text{ mm}$ width, $1.5 - 2.5\text{ m}$ depth) located directly beneath the cylindrical steel shell.
- **Structural Function:**
  1. Carries concentrated dead weight of the steel shell, roof superstructure, and wind/seismic overturning moments.
  2. Confines the compacted gravel/sand cushion beneath the tank bottom plate, preventing lateral expulsion of granular subgrade under hydrostatic liquid head.
  3. Provides a stable, level benchmark for precision erection of steel shell plates.
- **Hoop Tension Design:** The internal lateral earth pressure and hydrostatic surcharge generate circumferential hoop tension in the ring wall:
  $$T_{hoop} = \sigma_{h} \cdot r_{tank} \cdot h_{wall}$$
  Reinforcement must be designed as a water-retaining tension member per **IS 3370 (Part 2)** with crack width limited to $\le 0.1\text{ mm}$.

---

## 3. Industrial Plant Drainage Networks (OISD-STD-109 / OISD-STD-118)

Refineries and petrochemical complexes strictly segregate industrial wastewater into distinct closed and open gravity collection systems:

```
┌────────────────────────────────────────────────────────────────────────┐
│                   REFINERY SEWER SEGREGATION MATRIX                    │
├───────────────────────────────────┬────────────────────────────────────┤
│ 1. Oily Water Sewer (OWS)         │ 2. Contaminated Rainwater (CRWS)   │
│ • Continuously collects process   │ • Collects first 15-20 minutes of  │
│   water, pump seal flushes, and   │   storm runoff from process paving │
│   sampling drains.                │ • Diverted to Storm Water Basin /  │
│ • Piped to API Oil-Water Separator│   ETP prior to discharge.          │
├───────────────────────────────────┼────────────────────────────────────┤
│ 3. Clean Stormwater Sewer (CSW)   │ 4. Chemical / Acid Sewer           │
│ • Uncontaminated runoff from roofs│ • Neutralization pits with acid-   │
│   and green peripheral areas.     │   resistant brick lining.          │
│ • Discharged to external natural  │ • Handled separately from oily     │
│   drainage after monitoring.      │   hydrocarbon sewers.              │
└───────────────────────────────────┴────────────────────────────────────┘
```

### Hydraulic Design Rules:
- **Minimum Self-Cleaning Velocity:** Gravity sewer lines must maintain a minimum velocity $v \ge 0.9\text{ m/s}$ at half-full flow (Manning's formula) to prevent deposition of heavy petroleum sludges and silt.
- **Vapor Traps & Liquid Seals:** Every catch basin and drain connection inside hydrocarbon processing units must feature a mandatory liquid seal (P-trap) with minimum $100\text{ mm}$ water seal depth to prevent back-propagation of explosive hydrocarbon vapors through the sewer network.
- **Flame Arrestors:** Concrete manholes located on OWS lines must feature sealed covers with individual vent pipes equipped with flame arrestor mesh conforming to OISD regulations.

---

## 4. Concrete Durability in Aggressive Refinery Environments (IS 456 Table 4 & 5)

Concrete structures in refineries face severe chemical deterioration mechanisms:
1. **Sulfate Attack:** Exposure to hydrogen sulfide ($H_2S$), sour water, and ammonium sulfate vapors:
   - Use Sulfate Resisting Portland Cement (SRPC) conforming to IS 12330 or Portland Slag Cement (PSC) conforming to IS 455.
   - Minimum cement content $\ge 360\text{ kg/m}^3$, maximum water-cement ratio $w/c \le 0.45$.
2. **Chloride Attack (Coastal Refineries - Jamnagar, Visakhapatnam, Lekki):**
   - High risk of rebar pitting corrosion. Use mineral admixtures (Fly ash $\ge 25\%$ or Ground Granulated Blast Furnace Slag $\ge 50\%$) to reduce concrete permeability.
   - Clear concrete cover $\ge 50\text{ mm}$ for foundations and $\ge 40\text{ mm}$ for superstructures.
