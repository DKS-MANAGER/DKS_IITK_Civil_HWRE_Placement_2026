# Bar Bending Schedule (BBS) & Detailing Standards

> **Scope:** Preparation of Bar Bending Schedules for transmission tower pad and chimney foundations, cutting length formulas, hook allowances, and bend deductions per IS 2502 and SP 34 `[STANDARD]`.

---

## 1. Standard BBS Mathematical Formulations (IS 2502 / SP 34)

Reinforcement steel rebar (Fe 500D) undergoes elongation when bent around mandrels. The cutting length must account for hooks and deductions:

```
┌────────────────────────────────────────────────────────────────────────┐
│                   STANDARD BEND DEDUCTIONS & HOOK RULES                │
├────────────────────┬───────────────────────────────────────────────────┤
│ 45° Bend Deduction │ Deduct 1 × d (where d = rebar diameter)           │
│ 90° Bend Deduction │ Deduct 2 × d                                      │
│ 135° Bend Deduction│ Deduct 3 × d                                      │
│ Standard 90° Hook  │ Add 8 × d (minimum hook length)                   │
│ Standard 180° Hook │ Add 9 × d (or 4d + bend allowance)                │
│ Minimum Lap Length │ 50 × d for tension splice in Fe 500D concrete     │
└────────────────────┴───────────────────────────────────────────────────┘
```

---

## 2. Worked Bar Bending Schedule: Tower Chimney & Pad

### Sample Structure Parameters
- Pad Dimensions: $2,400\text{ mm} \times 2,400\text{ mm} \times 500\text{ mm}$ thick. Clear cover $= 50\text{ mm}$.
- Chimney Dimensions: $500\text{ mm} \times 500\text{ mm} \times 2,500\text{ mm}$ high. Clear cover $= 75\text{ mm}$.
- Bottom Reinforcement: 12 mm dia @ 150 mm c/c both ways.
- Top Reinforcement: 12 mm dia @ 150 mm c/c both ways.
- Chimney Verticals: 8 Nos — 16 mm dia bars with $300\text{ mm}$ L-bends into the pad.
- Chimney Lateral Ties: 8 mm dia @ 150 mm c/c.

```
BAR TYPES SCHEMATIC
[Bar 1 & 2] Pad Bottom/Top Mesh Rebar
            ┌─────────────────────────────────────────┐
            │   Length = 2400 - 2(50) = 2300 mm       │
            └─ U-bend (200 mm each side) ─────────────┘

[Bar 3] Chimney Vertical Rebar
        │ 2500 mm Chimney Height
        │ + 400 mm Embedment into Pad
        │ - 75 mm Top Cover = 2825 mm
        └─── 300 mm L-Bend into Footing Base

[Bar 4] Chimney Lateral Tie (Stirrup)
        ┌─────────────┐ Outer Dim: 350 mm × 350 mm
        │             │ 135° Anti-Seismic Hooks (10d = 80 mm)
        └─────────────┘
```

### Complete BBS Table Calculation

| Bar Mark | Description | Dia ($d$) | No. of Bars | Cutting Length Calculation (mm) | Cutting Length ($L_c$) (m) | Total Length (m) | Unit Weight ($\text{kg/m}$) ($d^2/162$) | Total Weight ($\text{kg}$) |
|---|---|---|---|---|---|---|---|---|
| **B1** | Pad Bottom Mesh (X & Y) | $12\text{ mm}$ | $2 \times 16 = 32$ | $2300 + 2(200) - 2(2 \times 12) = 2652\text{ mm}$ | $2.65\text{ m}$ | $84.80\text{ m}$ | $0.888\text{ kg/m}$ | $75.30\text{ kg}$ |
| **B2** | Pad Top Mesh (X & Y) | $12\text{ mm}$ | $2 \times 16 = 32$ | $2300 + 2(200) - 2(2 \times 12) = 2652\text{ mm}$ | $2.65\text{ m}$ | $84.80\text{ m}$ | $0.888\text{ kg/m}$ | $75.30\text{ kg}$ |
| **V1** | Chimney Main Verticals | $16\text{ mm}$ | $8$ | $2825 + 300 - (2 \times 16) = 3093\text{ mm}$ | $3.09\text{ m}$ | $24.72\text{ m}$ | $1.578\text{ kg/m}$ | $39.01\text{ kg}$ |
| **T1** | Chimney Lateral Ties | $8\text{ mm}$ | $18$ | $4(350) + 2(80) - 3(2 \times 8) - 2(3 \times 8) = 1464\text{ mm}$ | $1.46\text{ m}$ | $26.28\text{ m}$ | $0.395\text{ kg/m}$ | $10.38\text{ kg}$ |
| **TOTAL** | **Single Leg Steel** | — | — | — | — | — | — | **$200.0\text{ kg}$** |
| **TOTAL** | **Full Tower (4 Legs)**| — | — | — | — | — | — | **$800.0\text{ kg}$ ($0.80\text{ Ton}$)** |
