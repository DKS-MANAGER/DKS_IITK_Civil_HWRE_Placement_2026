# Case Study 4: Complete BOQ, Detailed BBS & Material Reconciliation

> **Scope:** Full-scope quantity estimation, Bar Bending Schedule, and material reconciliation for a transmission line tension section `[PRACTICE]`.

---

## 1. Line Section Overview
- **Project Scope:** 4 consecutive 400 kV D/C towers (1 Type C Tension Tower + 3 Type A Suspension Towers).
- **Foundation Type:** Standard Pad & Chimney foundations (4 legs per tower = 16 legs total).
  - Type A Tower Pad: $2.4\text{ m} \times 2.4\text{ m} \times 0.5\text{ m}$; Chimney $0.5\text{ m} \times 0.5\text{ m} \times 2.5\text{ m}$.
  - Type C Tower Pad: $3.2\text{ m} \times 3.2\text{ m} \times 0.6\text{ m}$; Chimney $0.6\text{ m} \times 0.6\text{ m} \times 2.8\text{ m}$.

---

## 2. Quantity Take-Off Consolidation

| Item Description | Type A (Qty for 3 Towers = 12 Legs) | Type C (Qty for 1 Tower = 4 Legs) | Total Contract BOQ Quantity |
|---|---|---|---|
| **Earthwork Pit Excavation** | $12 \times 28.8\text{ m}^3 = 345.6\text{ m}^3$ | $4 \times 51.2\text{ m}^3 = 204.8\text{ m}^3$ | **$550.4\text{ m}^3$** |
| **PCC Mud Mat (M10, 100mm)** | $12 \times 0.676\text{ m}^3 = 8.11\text{ m}^3$ | $4 \times 1.156\text{ m}^3 = 4.62\text{ m}^3$ | **$12.73\text{ m}^3$** |
| **RCC M30 Concrete** | $12 \times 3.505\text{ m}^3 = 42.06\text{ m}^3$ | $4 \times 7.152\text{ m}^3 = 28.61\text{ m}^3$ | **$70.67\text{ m}^3$** |
| **Formwork Area** | $12 \times 9.80\text{ m}^2 = 117.6\text{ m}^2$ | $4 \times 14.40\text{ m}^2 = 57.6\text{ m}^2$ | **$175.2\text{ m}^2$** |
| **Rebar (Fe 500D)** | $12 \times 200.0\text{ kg} = 2,400\text{ kg}$ | $4 \times 380.0\text{ kg} = 1,520\text{ kg}$ | **$3,920\text{ kg}$ ($3.92\text{ MT}$)** |
| **Structural Steel Towers** | $3 \times 16.50\text{ MT} = 49.50\text{ MT}$ | $1 \times 24.80\text{ MT} = 24.80\text{ MT}$ | **$74.30\text{ MT}$** |

---

## 3. Comprehensive Bar Bending Schedule (BBS) for Type A Foundation Leg

```
REINFORCEMENT CONFIGURATION (Single Leg)
- Pad Footing: 2400 mm x 2400 mm x 500 mm. Clear cover = 50 mm.
- Bottom Mesh: 12 mm dia @ 150 mm c/c both ways with 200 mm U-bends.
- Top Mesh: 12 mm dia @ 150 mm c/c both ways with 200 mm U-bends.
- Chimney: 500 mm x 500 mm x 2500 mm. Clear cover = 75 mm.
- Verticals: 8 Nos 16 mm dia with 300 mm L-bend into footing.
- Lateral Ties: 8 mm dia @ 150 mm c/c (135° anti-seismic hooks).
```

### Detailed BBS Schedule Table

| Bar Mark | Description | Dia ($d$, mm) | Nos per Leg | Cutting Length Calculation (mm) | Cutting Length ($L_c$, m) | Total Length (m) | Unit Weight ($d^2/162$, kg/m) | Total Weight (kg) |
|---|---|---|---|---|---|---|---|---|
| **B1** | Pad Bottom Mesh (X & Y) | 12 | 32 | $2300 + 2(200) - 2(2 \times 12) = 2652$ | 2.65 | 84.80 | 0.888 | 75.30 |
| **B2** | Pad Top Mesh (X & Y) | 12 | 32 | $2300 + 2(200) - 2(2 \times 12) = 2652$ | 2.65 | 84.80 | 0.888 | 75.30 |
| **V1** | Chimney Verticals | 16 | 8 | $2825 + 300 - (2 \times 16) = 3093$ | 3.09 | 24.72 | 1.578 | 39.01 |
| **T1** | Chimney Ties (Stirrups) | 8 | 18 | $4(350) + 2(80) - 3(2 \times 8) - 2(3 \times 8) = 1464$ | 1.46 | 26.28 | 0.395 | 10.38 |
| **SUBTOTAL** | **Single Leg Rebar** | — | — | — | — | — | — | **199.99 kg ($pprox 200.0$ kg)** |
| **TOTAL** | **Type A Tower (4 Legs)** | — | — | — | — | — | — | **800.0 kg (0.800 MT)** |

---

## 4. Material Take-Off & Theoretical vs. Actual Reconciliation

### Concrete Mix Reconciliation (M30 Grade per $\text{m}^3$)
- Total M30 Concrete Volume $= 70.67\text{ m}^3$.
- Standard Mix Design proportions (per $\text{m}^3$): Cement $= 380\text{ kg}$, Fine Aggregate $= 680\text{ kg}$, Coarse Aggregate ($20\text{ mm} + 10\text{ mm}$) $= 1,180\text{ kg}$, Water $= 160\text{ L}$.
- Wastage Allowance: Concrete $= 2.5\%$, Rebar $= 3.0\%$, Structural Steel bolts $= 2.0\%$.

| Material | Theoretical Consumption | Construction Wastage Factor | Net Required Procurement Quantity | Commercial Packaging |
|---|---|---|---|---|
| **OPC 53 Cement** | $70.67 \times 380 = 26,855\text{ kg}$ | $+2.5\%$ | $27,526\text{ kg}$ | **551 Bags (50 kg each)** |
| **Coarse Sand (Zone II)** | $70.67 \times 680 = 48,056\text{ kg}$ | $+5.0\%$ | $50,459\text{ kg}$ | **50.5 Metric Tonnes** |
| **Aggregate (20mm/10mm)** | $70.67 \times 1,180 = 83,391\text{ kg}$ | $+3.5\%$ | $86,310\text{ kg}$ | **86.3 Metric Tonnes** |
| **Fe 500D Rebar** | $3,920\text{ kg}$ | $+3.0\%$ | $4,038\text{ kg}$ | **4.04 Metric Tonnes** |
| **Tower Structural Steel** | $74.30\text{ MT}$ | $+1.5\%$ (spares/galv) | $75.41\text{ MT}$ | **75.41 Metric Tonnes** |
| **Foundation Bolts / Cleats** | 64 Sets | $+5.0\%$ | 68 Sets | **68 Fastener Sets** |
