# CIVIL & STRUCTURAL ENGINEERING FOR INDUSTRIAL GAS FACILITIES

## 1. Foundation Engineering for Cryogenic Tanks & Plant Equipment
Foundations supporting industrial cryogenic storage tanks, ASU cold boxes, and heavy rotating compressors encounter severe static, dynamic, and thermal loads requiring specialized civil design.

```mermaid
flowchart TD
    subgraph CryoFoundation["Anti-Frost Heave Cryogenic Tank Foundation"]
        A["Cryogenic Storage Tank (-196°C Inner Vessel)"] --> B["Elevated Reinforced Concrete Raft / Cap (IS 456 M35 Concrete)"]
        B --> C["Air Gap (Natural Ambient Air Ventilation) OR Sub-Slab Electric Heating Cables"]
        C --> D["Short Stiff RC Pedestals / Columns (Preventing Ground Cold Penetration)"]
        D --> E["Pile Foundation (Bored Cast-in-Situ Piles to Bearing Strata)"]
    end
```

### Critical Design Considerations:
1. **Frost Heave Prevention (Thermal Isolation)**:
   - *Failure Mechanism*: If a cryogenic tank rests directly on an unheated, ground-level concrete slab, continuous thermal conduction chills the subsoil below $0^\circ\text{C}$. Pore water freezes into ice lenses, expanding by $9\%$. Ice lens expansion exerts massive upward heave pressures ($>2.0\text{ MPa}$), cracking concrete slabs, distorting tank shell plates, and snapping bottom piping connections.
   - *Civil Engineering Solutions*:
     a. **Elevated Pile Cap**: Mount the tank base plate on an elevated reinforced concrete slab supported on short circular pedestals ($0.6\text{ to }1.0\text{ m}$ clearance), allowing natural ambient air cross-ventilation underneath.
     b. **Heated Sub-Base**: For ground-level raft slabs, install continuous mineral-insulated electrical heating cables or warm glycol circulation loops inside conduit pipes cast directly within the bottom lean concrete sub-base.
2. **Differential Settlement Limits**:
   - Maximum allowable angular distortion between tank center and outer rim: $\delta / L \le 1/500$ (per API 650 / IS 1893).
   - Excessive differential settlement causes ovalization of the double shell, outer shell buckling, and rupture of rigid vacuum-insulated pipe interconnects.
3. **Dynamic Machine Foundations (Main Air Compressor & Cryogenic Pumps)**:
   - Foundations must comply with IS 2974 (Code of practice for design and construction of machine foundations).
   - The foundation block natural frequency ($f_n$) must avoid resonance with machine operating frequency ($f_0$):
     $$\text{High-tuned Foundation: } f_n \ge 1.25 f_0 \quad\text{or}\quad \text{Low-tuned Foundation: } f_n \le 0.80 f_0$$
   - Foundation mass ratio: $M_{\text{concrete block}} \ge 3.0 \times M_{\text{rotating machine}}$ (centrifugal compressor) and $\ge 5.0 \times M_{\text{reciprocating pump}}$.

---

## 2. Structural Steel Design & Pipe Rack Loading
1. **Industrial Pipe Racks**:
   - Multi-tier structural steel space frames fabricated from IS 2062 Grade E250 / E350 steel sections (ISMB, ISMC, ISA) designed per IS 800:2007 (Limit State Method).
   - *Load Combinations*:
     $$1.5 (DL + LL) \quad\text{(Gravity Only)}$$
     $$1.2 (DL + LL \pm WL/EQ) + 1.2 F_{\text{thermal}} \quad\text{(Wind/Seismic + Pipe Friction/Anchor)}$$
2. **Cold-Box Structural Enclosure**:
   - Vertical structural tower enclosing the cryogenic distillation columns and plate-fin exchangers.
   - Hermetically sealed and filled with expanded perlite.
   - Designed to resist hydrostatic horizontal pressure exerted by dry perlite insulation ($\rho_{\text{perlite}} \approx 80\text{ to }120\text{ kg/m}^3$) under settlement and seismic vibration, plus positive internal nitrogen purge pressure ($20\text{ to }50\text{ mbar}$).

---

## 3. Industrial Plant Layout, Separation Distances & PESO Regulations
*Statutory Reference: Petroleum and Explosives Safety Organisation (PESO) & Static and Mobile Pressure Vessels (Unfired) Rules (SMPV 2016)*

| Facility Interface / Parameter | Minimum Separation Distance | Regulatory / Practical Basis |
|---|---|---|
| **LOX Bulk Tank to Property Boundary / Fenceline** | $6.0\text{ to }15.0\text{ meters}$ (dependent on tank water capacity) | PESO SMPV Schedule III (Prevents external fire impingement on oxygen vessels). |
| **LOX Storage to Combustible Liquids / Hydrocarbon Storage** | $15.0\text{ meters}$ | NFPA 55 / SMPV Rules (Prevents oxygen-promoted hydrocarbon blast). |
| **Cylinder Filling Shed to Plant Administrative Buildings** | $15.0\text{ meters}$ | Blast overpressure safety corridor. |
| **Tank-to-Tank Clear Distance (Cryogenic Vessels)** | $D/2$ or minimum $2.0\text{ meters}$ | Thermal radiation and maintenance clearance. |
| **Emergency Fire Water Access Road Width** | Minimum $6.0\text{ meters}$ with $12.0\text{ m}$ turning radius | Continuous heavy fire tender maneuverability. |
