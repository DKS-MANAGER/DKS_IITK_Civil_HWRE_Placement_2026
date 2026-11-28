# Oil & Gas Industry Fundamentals for Civil Engineers

> **Module 02: Oil and Gas Industry Infrastructure**  
> **Target Role:** Engineer (Civil / Structural / Industrial Infrastructure)  
> **Relevance:** Refinery flowsheets, hazardous classification, equipment layout, and civil interface  
> **Evidence Level:** Verified Industrial Practice `[OFFICIALLY VERIFIED / OISD COMPLIANT]`

---

## 1. Refinery Process Flowsheet & Units

A petroleum refinery separates crude oil into boiling-point fractions and converts heavy, low-value hydrocarbons into clean fuels (LPG, gasoline, jet fuel, diesel) and petrochemical feedstocks.

```
                  ┌────────────────────────┐
                  │   Atmospheric Crude    │──► Light Gases / LPG
                  │   Distillation (CDU)   │──► Naphtha ──► Catalytic Reforming
                  └───────────┬────────────┘──► Kerosene / Jet Fuel
                              │               ──► Diesel ──► Hydrotreating (DHDT)
                              ▼ Atmospheric Residue
                  ┌────────────────────────┐
                  │    Vacuum Crude        │──► Vacuum Gas Oil (VGO) ──► FCCU / Hydrocracker
                  │   Distillation (VDU)   │──► Light Vacuum Gas Oil
                  └───────────┬────────────┘
                              ▼ Vacuum Residue
                  ┌────────────────────────┐
                  │    Delayed Coking /    │──► Petroleum Coke (Petcoke)
                  │   Visbreaking (DCU)    │──► Gas Oils / Cracked Distillates
                  └────────────────────────┘
```

### Key Process Units and Civil Interface:
1. **Crude Distillation Unit (CDU) & Vacuum Distillation Unit (VDU):**
   - Tall fractionating towers (height 40-70 m, diameter 3-8 m).
   - High wind overturning moments and seismic base shears requiring massive reinforced concrete octagon or circular mat/pile caps.
   - Associated fired heaters (furnaces) with refractory linings requiring heat-resistant concrete foundations.
2. **Fluid Catalytic Cracking Unit (FCCU) & Hydrocracker:**
   - Converts heavy VGO into gasoline and diesel. Operates at high temperature (500-550°C) and pressure (up to 150-200 bar in hydrocrackers).
   - Heavy reactor-regenerator structural towers (height up to 80 m, dead load >3000 tonnes) supported on high-strength structural steel frames.
   - Severe dynamic vibrations from air blowers and catalyst transfer lines.
3. **Delayed Coker Unit (DCU):**
   - Features tall vertical coke drums (pairs of 4-8 drums, 30 m height, 8 m diameter).
   - High cyclic thermal loading during 24-hour quench cycles causing significant expansion and foundation fatigue.
   - Coke pit and coke cutting water drainage system with high abrasion and solids slurry.
4. **Sulfur Recovery Unit (SRU):**
   - Converts toxic hydrogen sulfide ($H_2S$) into elemental liquid sulfur.
   - Aggressive chemical environment: concrete sulfur pits require acid-resistant brick lining and specialized polymer coatings to prevent biogenic sulfuric acid corrosion.

---

## 2. Industrial Equipment Classification & Civil Foundation Design

In an industrial plant, equipment is categorized by its operational characteristics, directly determining the civil design methodology:

```
┌────────────────────────────────────────────────────────────────────────┐
│                   INDUSTRIAL EQUIPMENT TAXONOMY                        │
├───────────────────────────────────┬────────────────────────────────────┤
│ 1. Static Equipment               │ 2. Dynamic / Rotating Equipment   │
│ • Fractionating Columns / Towers  │ • Centrifugal / Reciprocating Pumps│
│ • Horizontal Heat Exchangers      │ • Centrifugal / Screw Compressors  │
│ • Vertical Pressure Vessels       │ • Gas / Steam Turbines             │
│ • Atmospheric Storage Tanks       │ • Extruders, Mixers, Centrifuges   │
│ • Pipe Racks and Cable Bridges    │ • Air Cooled Exchanger (Fin Fans)  │
└───────────────────────────────────┴────────────────────────────────────┘
```

### Civil Design Directives:
1. **Static Equipment Foundations:**
   - Governed by dead weight, operating liquid content, wind drag (IS 875-3), and seismic lateral force (IS 1893-4).
   - Critical check: Overturning stability (factor of safety $\ge 1.5$ under wind/seismic) and sliding stability ($\ge 1.5$).
   - Soil pressure check: No tension allowed under normal operating conditions; maximum edge pressure under factored wind/seismic must not exceed allowable bearing capacity ($q_{allow} \times 1.25$ per IS 1893).
2. **Dynamic Equipment Foundations (IS 2974):**
   - Governed by machine-induced unbalanced dynamic forces and moments.
   - **Tuning Philosophy:** Foundations must be either low-tuned ($f_n < 0.8 f_o$) or high-tuned ($f_n > 1.2 f_o$). Resonance window ($0.8 \le f_n/f_o \le 1.2$) is strictly prohibited.
   - **Mass Ratio:** The mass of the concrete foundation must be at least 3 to 5 times the mass of the rotating machine (for reciprocating machines, at least 5 times).
   - **Vibration Amplitude:** Peak-to-peak displacement at bearing housings must not exceed 20 to 50 microns ($0.02 - 0.05\text{ mm}$) to prevent mechanical trip or bearing failure.

---

## 3. Storage Tanks & Secondary Containment (API 650 & OISD-STD-118)

Atmospheric storage tanks store crude oil, intermediate naphtha, gasoline, diesel, and water:
- **Tank Diameters:** Up to 60-80 meters with heights of 15-20 meters.
- **Foundation Types:**
  1. **Reinforced Concrete Ring Wall Foundation:** Used for good-to-medium soils. An RCC ring wall confines a compacted granular gravel/sand pad beneath the tank floor. The ring wall carries the heavy concentrated shell load, while the sand pad uniformly supports the hydrostatic liquid head.
  2. **Crushed Stone Ring Wall / Earth Foundation:** Economical foundation for competent uniform soils with low water table.
  3. **Piled Concrete Slab:** Employed in weak, compressible marine clays or soft alluvium to prevent intolerable total or differential settlement.
- **Dyke Wall (Bund Wall) & Secondary Containment:**
  - Mandated by **OISD-STD-118**: Storage tanks for Class A and B hydrocarbons must be enclosed within an impermeable earthen or RCC dyke wall.
  - **Volumetric Capacity:** Dyke enclosure must hold the entire volume of the largest tank enclosed plus allowance for rainwater and 20 cm freeboard.
  - **Impermeability:** The containment floor and dyke walls must be lined with compacted clay, geomembrane liners (HDPE), or RCC slabs to prevent hydrocarbon infiltration into groundwater during accidental spills.

---

## 4. Hazardous Area Classification & Safety Clearances (OISD-STD-118)

Refineries are classified into hazard zones based on the likelihood and duration of explosive gas/vapor atmospheres:
- **Zone 0:** Explosive gas atmosphere present continuously or for long periods (>1000 hours/year). Inside storage tanks or closed process vessels.
- **Zone 1:** Explosive atmosphere likely to occur in normal operation (10-1000 hours/year). Around relief valves, pump seals, sampling points.
- **Zone 2:** Explosive atmosphere not likely in normal operation, and if it occurs, exists only for a short time (<10 hours/year). General process plant grade level around piping flanges.

### Civil & Layout Implications:
1. **Control Rooms & Sub-stations:** Must be located in non-hazardous / safe areas outside Zone 2, situated upwind of prevailing wind directions relative to process units. Control rooms in hazardous proximity must be blast-resistant structures designed to withstand overpressures of 0.2 to 0.5 bar.
2. **Minimum Separation Distances (OISD-STD-118 Table 1):**
   - Between process units and storage tanks: Minimum 45 to 60 meters.
   - Between flare stack and nearest process unit: Minimum 90 meters (governed by thermal radiation intensity $\le 4.73\text{ kW/m}^2$ at boundary).
   - Between boundary wall and process units: Minimum 30 to 50 meters.
