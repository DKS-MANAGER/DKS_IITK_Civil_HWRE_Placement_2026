# Geotechnical Investigation: Report Interpretation for Transmission Foundations

> **Scope:** Extracting design parameters from soil borehole logs, corrected SPT $N$-values, groundwater table fluctuations, shear strength parameters, and coastal soil aggressiveness `[STANDARD]` `[TEXTBOOK]`.

---

## 1. Structure of a Geotechnical Investigation Report

In transmission line engineering, geotechnical investigation reports typically provide borehole logs drilled every $2 - 3\text{ km}$ along straight runs and at every heavy angle/crossing tower location:

```
                            BOREHOLE LOG DATA EXTRACTION
                                         │
        ┌────────────────────────────────┼────────────────────────────────┐
        ▼                                ▼                                ▼
  Soil Stratification            Strength Parameters              Corrosion Parameters
  - Depth of layers              - SPT N-values (corrected)       - Soil pH
  - Soil classification          - Cohesion (c) & Friction (φ)   - Sulfate content (SO4)
  - Groundwater Table (GWT)      - Bulk/Submerged unit weight     - Chloride content (Cl)
```

---

## 2. Soil Parameters Required for Tower Foundation Design

The structural engineer must extract the following critical parameters for each tower location:

| Geotechnical Parameter | Symbol | Engineering Unit | Primary Application in Tower Design | Typical Range in Coastal Gujarat / Jamnagar |
|---|---|---|---|---|
| **Corrected SPT $N$-value** | $N_{60} / (N_1)_{60}$ | Blows / $30\text{ cm}$ | Empirical bearing capacity, settlement, pile shaft friction. | $3 - 8$ (Top marine clay); $15 - 35$ (Deeper silt/sand); $>50$ (Weathered rock). |
| **Angle of Internal Friction** | $\phi$ | Degrees ($^\circ$) | Soil bearing capacity factors ($N_c, N_q, N_\gamma$) and uplift frustum angle. | $0^\circ$ (Pure clay, undrained) to $28^\circ - 34^\circ$ (Sandy strata). |
| **Cohesion** | $c$ | $\text{kN/m}^2$ (kPa) | Cohesive bearing resistance and foundation undercut shear. | $15 - 40\text{ kPa}$ (Soft marine clay); $0\text{ kPa}$ (Granular sand). |
| **Moist Unit Weight** | $\gamma$ | $\text{kN/m}^3$ | Downward resisting weight against foundation uplift above GWT. | $16.5 - 18.5\text{ kN/m}^3$. |
| **Submerged Unit Weight** | $\gamma'$ | $\text{kN/m}^3$ | Resisting weight against foundation uplift **below GWT**: $\gamma' = \gamma_{sat} - \gamma_w$. | $7.5 - 9.0\text{ kN/m}^3$ (Massive $50\%$ drop in uplift capacity!). |
| **Groundwater Table** | GWT | $\text{m}$ below GL | Dictates whether dry or submerged soil parameters govern. | $0.0\text{ m} - 1.5\text{ m}$ (Tidal coastal zone / monsoon high). |

---

## 3. SPT $N$-Value Corrections

Raw field SPT blow counts ($N_{field}$) must be corrected before calculating bearing or pile capacity:
1. **Dilatancy Correction (for saturated fine sands/silts when $N > 15$):**
   $$N' = 15 + 0.5 (N_{field} - 15)$$
2. **Overburden Pressure Correction (Liao & Whitman):**
   $$N_{60} = C_N \cdot N' = \sqrt{\frac{98}{\sigma_v'}} \cdot N' \quad (C_N \le 2.0)$$
   where $\sigma_v'$ is effective overburden pressure in $\text{kPa}$.

---

## 4. Identifying Subsurface Pitfalls & Aggressiveness

1. **High Groundwater Table (Jamnagar Coastal Context):** Always assume the groundwater table can rise to the natural ground level during monsoons ($GWT = 0.0\text{ m}$). Buoyant uplift reduces the effective weight of soil resisting tower uplift by over **$50\%$**!
2. **Marine Clay & Sulfate Attack:** Geotechnical reports in coastal Saurashtra frequently show high sulfate ($\text{SO}_4 > 0.5\%$) and chloride levels.
   - **Mitigation:** Mandate **Sulfate Resistant Portland Cement (SRPC)** or fly-ash blended OPC with water-cement ratio $w/c \le 0.45$ and minimum concrete cover of $75\text{ mm}$ per IS 456.
