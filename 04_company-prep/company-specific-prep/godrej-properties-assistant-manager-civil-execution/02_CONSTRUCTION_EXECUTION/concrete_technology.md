# Concrete Technology & Quality Control
## Material Science, Mix Proportioning, RMC Operations & Code Compliance

> **Core Standards:** IS 456:2000, IS 10262:2019, IS 383:2016, IS 516 series, IS 4926 (Ready-Mixed Concrete).

---

## 1. Concrete Materials & Quality Parameters

### A. Cement & Supplementary Cementitious Materials (SCMs)
- **Ordinary Portland Cement (OPC 43 / 53 Grade - IS 269):** High early strength gain; suitable for rapid cycle formwork stripping; requires diligent thermal management in mass pours.
- **Portland Pozzolana Cement (PPC - IS 1489 Part 1):** Incorporates 15-35% fly ash; lower heat of hydration, reduced porosity, enhanced sulfate resistance; requires extended curing (minimum 10 days).
- **Ground Granulated Blast-Furnace Slag (GGBS - IS 16714):** 40-70% replacement in marine and substructure concrete; superior chloride binding and low heat; ideal for basement retaining walls.

### B. Aggregates (IS 383:2016)
- **Coarse Aggregates (20mm & 10mm down):** Graded aggregate combination (typically 60% 20mm + 40% 10mm) to achieve maximum packing density and minimum void ratio. Combined Flakiness and Elongation Index must not exceed **35%**.
- **Fine Aggregates (Crushed Sand / M-Sand):** Graded into Zones I to IV. Zone II is standard for structural concrete. Silt content (particles $< 75\mu\text{m}$) must be $< 3\text{\%}$ for natural sand and $< 8\text{\%}$ for manufactured sand.

### C. Chemical Admixtures (IS 9103)
- **Polycarboxylate Ether (PCE) Superplasticizers:** Third-generation hyper-plasticizers providing 25-35% water reduction at low dosages (0.5-1.2% by weight of cement). Disperses cement particles through steric hindrance, maintaining workability for 90-120 minutes during transit.

---

## 2. Concrete Mix Proportioning (IS 10262:2019 Step-by-Step)

```
[Step 1: Determine Target Mean Strength: f_m = f_ck + 1.65 * sigma]
                             |
                             v
[Step 2: Select Water-Cement Ratio (w/c) from Durability Table 5 of IS 456]
                             |
                             v
[Step 3: Select Water Content based on Aggregate Size & Desired Slump]
                             |
                             v
[Step 4: Calculate Cementitious Content: C = Water / (w/c)]
                             |
                             v
[Step 5: Estimate Coarse & Fine Aggregate Volumes from Packing Curves]
                             |
                             v
[Step 6: Adjust Proportions for Aggregate Moisture & Absorption]
```

### Numerical Example: M30 Grade Mix Proportioning
1. **Design Target:** Characteristic strength $f_{ck} = 30\text{ MPa}$. Exposure: Severe.
2. **Standard Deviation:** $\sigma = 5.0\text{ MPa}$ per IS 456 Table 8.
   $$\text{Target Mean Strength } f_m = 30 + 1.65(5.0) = 38.25\text{ MPa}$$
3. **W/C Ratio:** Maximum free w/c for Severe exposure is $0.45$. Select design $w/c = 0.42$.
4. **Water Content:** For 20mm aggregate and 150mm slump with PCE superplasticizer (25% water reduction):
   $$\text{Base Water} = 186\text{ kg/m}^3 \times (1 - 0.25) = 139.5\text{ kg/m}^3 \approx 140\text{ kg/m}^3$$
5. **Cement Content:**
   $$C = \frac{140}{0.42} = 333.3\text{ kg/m}^3 \quad (\ge 320\text{ kg/m}^3 \text{ minimum per Table 5, OK})$$

---

## 3. RMC Site Management & Transit Verification

1. **Delivery Challan Audit:** Every transit mixer batch sheet must be audited for: Batching time, grade, actual weighed quantities of cement, water, aggregate, admixture dosage, and water-cement ratio. Batching tolerances: Cement/Water $\pm 2\text{\%}$; Aggregates $\pm 3\text{\%}$.
2. **Slump Verification (IS 1199):** Measure slump immediately upon arrival on site.
   - Pumping concrete allowable slump: **150 mm to 175 mm**.
   - If slump is low due to transit delay, **NEVER ADD SITE WATER**. Redose with approved superplasticizer under the supervision of the QC Engineer and mix at high speed for 3 minutes.
3. **Discharge Time Limit (IS 4926):** Maximum allowable time from batching to complete discharge is **2.0 hours** (or as extended by set-retarding admixtures). Reject mixers exceeding 3.0 hours.

---

## 4. Concrete Curing Regimes (IS 456 Clause 12)

| Cement Type | Exposure Condition | Minimum Continuous Curing Period | Recommended Curing Method |
|---|---|---|---|
| **OPC 43 / 53** | Normal Ambient | **7 days** | Ponding on slabs; continuous wet burlap on columns. |
| **PPC / GGBS / Fly Ash** | Normal Ambient | **10 days** | Wet hessian cloth wrapped with 100-micron polythene sheet. |
| **Any Cement** | Hot Weather / Arid ($> 35^\circ\text{C}$) | **14 days** | Continuous mist spraying, water ponding, or membrane compounds. |

---

## 5. Cube Sampling & Acceptance Criteria (IS 456 Clause 15)

- **Sampling Frequency:**
  - 1-5 cu.m: 1 sample (3 cubes for 7-day, 3 cubes for 28-day)
  - 6-15 cu.m: 2 samples
  - 16-30 cu.m: 3 samples
  - 31-50 cu.m: 4 samples
  - $> 50\text{ cu.m}$: $4 + 1$ additional sample for each additional 50 cu.m or part thereof.
- **Mandatory Acceptance Rule (Cl 15.4):**
  1. Mean of 4 consecutive non-overlapping samples $\ge f_{ck} + 0.825\sigma$ (or $f_{ck} + 3\text{ N/mm}^2$, whichever is higher).
  2. Any individual test result $\ge f_{ck} - 3\text{ N/mm}^2$.
