# STATUTORY CODES, DESIGN STANDARDS & REGULATORY COMPLIANCE

## 1. Statutory Indian Regulations & Regulatory Bodies
Compliance with Indian statutory regulations is legally mandatory for constructing, testing, and commissioning industrial gas plants:

| Regulatory Body / Act | Statutory Scope | Critical Clauses & Mandates |
|---|---|---|
| **Petroleum and Explosives Safety Organisation (PESO)** | Department for Promotion of Industry and Internal Trade (DPIIT), Ministry of Commerce & Industry. Approves plant layouts, storage tanks, and filling operations. | Mandates prior approval of plot plans and mechanical drawings before starting foundation excavation for cryogenic pressure vessels. |
| **Static and Mobile Pressure Vessels (Unfired) Rules (SMPV 2016)** | Governs storage, fabrication, inspection, and transportation of compressed and liquefied gases in vessels $>1000\text{ liters}$. | **Rule 18 / Schedule III**: Mandatory safety separation distances from storage vessels to property boundaries, fencelines, and ignition sources. Rule 22: Testing and certification of safety relief valves. |
| **Gas Cylinder Rules (GCR 2016)** | Governs manufacture, filling, handling, and inspection of portable gas cylinders. | Cylinder hydro-testing every 5 years; color coding; mandatory safety caps; tare weight verification; residual pressure retention. |
| **Factories Act (1948) & State Rules** | General factory health, ventilation, machine guarding, fire exits, and worker safety. | Factory license approval, structural stability certificates signed by a Competent Person. |

---

## 2. Technical Engineering Design Codes Matrix

```mermaid
flowchart TD
    A["Industrial Gas Plant Engineering"] --> B["Cryogenic Pressure Vessels: ASME Sec VIII Div 1 / EN 13458"]
    A --> C["Cryogenic Piping: ASME B31.3 / EN 13480"]
    A --> D["Civil Foundations: IS 456 (Concrete) & IS 2974 (Machines)"]
    A --> E["Structural Steel: IS 800:2007 (Limit State) & AISC 360"]
    A --> F["Fire & Process Safety: NFPA 55 & CGA Publications"]
```

1. **Pressure Vessels**:
   - **ASME Boiler and Pressure Vessel Code Section VIII Division 1**: Mandatory design code for inner cryogenic pressure vessels. Specifies allowable stresses, weld joint efficiencies ($E = 1.0$ for 100% RT), and impact testing exemptions down to $-196^\circ\text{C}$ for 304L stainless steel (UG-84 / UHA-51).
   - **EN 13458**: Cryogenic vessels — Static vacuum insulated vessels.
2. **Process Piping**:
   - **ASME B31.3 (Process Piping)**: Code governing chemical and industrial gas piping. Categorizes liquid oxygen and high-pressure gases under Normal / Severe Fluid service.
3. **Civil & Structural Engineering**:
   - **IS 456:2000**: Code of practice for plain and reinforced concrete. Minimum M30/M35 grade concrete with sulfate-resistant / low-heat cement for industrial foundations.
   - **IS 800:2007**: Code of practice for general construction in steel.
   - **IS 1893 (Part 4)**: Criteria for earthquake resistant design of structures (industrial structures including stacks and liquid storage tanks).
4. **Compressed Gas Association (CGA) Standards**:
   - **CGA G-4.1**: Cleaning equipment for oxygen service (solvent degreasing, lint-free wiping, blacklight hydrocarbon inspection).
   - **CGA P-12**: Safe handling of cryogenic liquids.
