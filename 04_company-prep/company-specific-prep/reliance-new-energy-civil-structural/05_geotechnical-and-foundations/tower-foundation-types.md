# Transmission Tower Foundation Types, Selection Criteria & Soil-Structure Interaction

> **Scope:** Engineering classification, failure mechanisms, and selection matrices for Pad & Chimney, Under-Reamed Piles, Bored Cast-in-Situ Piles, and Rock Anchor Foundations per IS 4091:1979 and IS 2911 `[STANDARD]` `[OFFICIAL]`.

---

## 1. Learning Objectives
- Differentiate between shallow (pad-and-chimney) and deep (piled, rock anchor) tower foundation topologies.
- Evaluate the soil failure mechanisms: Truncated Frustum vs. Vertical Shear Cylinder vs. Deep Pile Shaft Friction.
- Structure a rigorous geotechnical decision matrix based on water table, soil classification, SPT $N$-value, and leg load envelopes.
- Analyze the structural interaction between the inclined tower steel stub, the concrete chimney, and the base footing pad.

---

## 2. Engineering Fundamentals
Transmission tower footings are unique among structural civil foundations because they are subjected to reversible, high-magnitude biaxial loading regimes:
- Under transverse gale winds, the two windward legs experience massive upward pullout (**Uplift $T_{max}$**), while the two leeward legs experience massive downward force (**Compression $C_{max}$**).
- Both footings simultaneously resist horizontal base shears ($V_T, V_L$) acting at the top of the foundation stub.

```
FOUNDATION SCHEMATICS:
    Pad & Chimney (Dry/Submerged Soil)        Bored Cast-in-Situ Pile (Soft/Marshy)
             [Tower Leg Stub]                           [Tower Leg Stub]
                    │                                          │
             ┌──────┴──────┐ Chimney                   ┌───────┴───────┐ Pile Cap
             │   Concrete  │ (RCC Column)              │  Reinforced   │
             │   Chimney   │                           └───────┬───────┘
      ───────┼─────────────┼─────── Ground Level      ────────┼──────── Ground Level
             │             │                                  │
             │             │                                  │ Bored Pile Shaft
         ┌───┴─────────────┴───┐ Base Pad                     │ (Skin Friction Q_s
         │      Concrete       │ (Resists Uplift              │  + End Bearing Q_b)
         └─────────────────────┘  via Soil Frustum)           ▼
```

---

## 3. Physical Interpretation
The structural efficiency of each foundation type depends on how it mobilizes the surrounding soil mass:
1. **Pad and Chimney:** Relies on gravity. The bottom concrete pad lifts a pyramid of overlying soil (soil frustum). The weight of this soil block plus foundation concrete counteracts the leg uplift.
2. **Under-Reamed Piles:** Relies on bulb mechanical interlock. One or two expanded bulbs ($2.5\times$ shaft diameter) anchor the pile beneath the active shrinkage zone of black cotton clay.
3. **Bored Cast-in-Situ Piles:** Relies on interface shear friction along a deep concrete cylinder ($15-25\text{ m}$) into competent bearing strata.
4. **Rock Anchor Foundations:** Relies on high-strength rock anchor tendons grouted into sound bed rock, mobilizing the tensile capacity of rock mass cones.

---

## 4. Comprehensive Foundation Selection Decision Matrix

| Soil Profile & Site Environment | Groundwater Table | Governing Leg Load Condition | Recommended Foundation Type | Key Design Standard |
|---|---|---|---|:---:|
| **Firm Sand / Dense Silt** ($(N_1)_{60} \ge 15$) | Deep ($> 4.0\text{ m}$ below GL) | Moderate Uplift ($T < 700\text{ kN}$) | **Normal Dry Pad & Chimney** | IS 4091:1979 |
| **Alluvial Silt / Sand** ($(N_1)_{60} \ge 12$) | High ($0 - 2.0\text{ m}$ below GL) | Moderate to High Uplift | **Wet / Submerged Pad & Chimney** | IS 4091:1979 |
| **Expansive Black Cotton Clay** ($PI > 30\%$) | Seasonal Fluctuations | Heaving / Shrinkage + Uplift | **Under-Reamed RCC Pile** (Double Bulb) | IS 2911 (Part 3): 1980 |
| **Soft Marine Clay / Marshy / River Bed** | Surface Level ($0.0\text{ m}$) | Extreme Uplift & Compression | **Bored Cast-in-Situ Pile Group** | IS 2911 (Part 1 / Sec 2) |
| **Hard Intact Rock / Basalt / Granite** | Any Depth | Uplift Dominant | **RCC Block with Grouted Rock Anchors** | IS 4091 / IS 11309 |
| **Fissured / Weathered Soft Rock** | Any Depth | Moderate Uplift & Bearing | **Spread Concrete Footing in Rock** | IS 4091:1979 |

---

## 5. Soil Failure Envelopes under Uplift

### A. Truncated Pyramid (Frustum) Method (IS 4091:1979)
Assumes that upon uplift pullout, the foundation pad lifts a truncated inverted pyramid of soil bounded by an angle of uplift $\theta$ with the vertical:
- For dry cohesionless soil: $\theta = 30^{\circ}$
- For submerged soil: $\theta = 20^{\circ}$
- For soft soil: $\theta = 15^{\circ}$

Volume of truncated inverted pyramid over a square footing of width $B$ and depth $D$:
$$V_{frustum} = D \cdot B^2 + 2 B D^2 \tan\theta + \frac{4}{3} D^3 \tan^2\theta$$

### B. Vertical Shear Cylinder Method
In cohesive soils ($c > 0$) or dense compact soils, failure occurs by vertical shearing along the perimeter surface of the footing:
$$U_{ult} = W_{concrete} + W_{soil\\_block} + 4 B D \cdot c_u + \frac{1}{2} K_0 \cdot \gamma' \cdot D^2 \cdot (4 B) \cdot \tan\delta$$
where $K_0$ is earth pressure at rest, and $\delta$ is soil-concrete friction angle.

---

## 6. Numerical Comparison: Dry vs. Submerged Pad & Chimney Footing

### Problem Statement
A $400\text{ kV}$ tower leg requires an ultimate uplift capacity $T_{ult} = 650.0\text{ kN}$.  
A trial Pad and Chimney foundation has:
- Base pad width: $B = 2.40\text{ m}$ (square), Thickness: $t_p = 0.40\text{ m}$
- Chimney dimension: $0.50\text{ m} \times 0.50\text{ m}$, Height: $h_c = 2.60\text{ m}$
- Total depth of foundation: $D = 3.00\text{ m}$
- Concrete unit weight: $\gamma_c = 24.0\text{ kN/m}^3$
- Soil bulk unit weight: $\gamma_{dry} = 18.0\text{ kN/m}^3$, Angle of uplift $\theta_{dry} = 30^{\circ}$
- Saturated soil unit weight: $\gamma_{sat} = 20.0\text{ kN/m}^3$, Submerged unit weight: $\gamma' = 10.19\text{ kN/m}^3$, $\theta_{sub} = 20^{\circ}$

**Evaluate:**
1. Compute ultimate uplift capacity in **Dry Soil**.
2. Compute ultimate uplift capacity assuming **Groundwater Table Rises to Ground Level**.
3. Determine whether the footing remains safe under submerged conditions.

### Step-by-Step Solution

#### Step 1: Self-Weight of Foundation Concrete ($W_{conc}$)
- Base Pad Volume:
  $$V_{pad} = B^2 \cdot t_p = (2.4)^2 \cdot 0.4 = 5.76 \cdot 0.4 = 2.304\text{ m}^3$$
- Chimney Volume:
  $$V_{chimney} = (0.5)^2 \cdot h_c = 0.25 \cdot 2.6 = 0.650\text{ m}^3$$
- Total Concrete Volume:
  $$V_c = 2.304 + 0.650 = 2.954\text{ m}^3$$
- Total Concrete Dry Weight:
  $$W_{conc,dry} = 2.954\text{ m}^3 \cdot 24.0\text{ kN/m}^3 = 70.90\text{ kN}$$

#### Step 2: Uplift Capacity in Dry Soil ($\theta = 30^{\circ}$)
Depth of soil above pad: $D_s = D - t_p = 3.00 - 0.40 = 2.60\text{ m}$.
For $\theta = 30^{\circ}$, $\tan(30^{\circ}) = 0.57735$, $\tan^2(30^{\circ}) = 0.3333$.
Volume of truncated soil frustum above pad (excluding chimney volume):
$$V_{soil,gross} = D_s \cdot B^2 + 2 B D_s^2 \tan\theta + \frac{4}{3} D_s^3 \tan^2\theta$$
$$D_s \cdot B^2 = 2.60 \cdot (2.4)^2 = 2.60 \cdot 5.76 = 14.976\text{ m}^3$$
$$2 B D_s^2 \tan\theta = 2 \cdot 2.4 \cdot (2.60)^2 \cdot 0.57735 = 4.8 \cdot 6.76 \cdot 0.57735 = 18.734\text{ m}^3$$
$$\frac{4}{3} D_s^3 \tan^2\theta = \frac{4}{3} \cdot (2.60)^3 \cdot 0.3333 = 1.3333 \cdot 17.576 \cdot 0.3333 = 7.811\text{ m}^3$$
$$V_{soil,gross} = 14.976 + 18.734 + 7.811 = 41.521\text{ m}^3$$
Deduct chimney displacement:
$$V_{soil,net} = 41.521 - 0.650 = 40.871\text{ m}^3$$
- Soil Weight:
  $$W_{soil,dry} = 40.871\text{ m}^3 \cdot 18.0\text{ kN/m}^3 = 735.68\text{ kN}$$
- Total Dry Uplift Resistance:
  $$U_{dry} = W_{conc,dry} + W_{soil,dry} = 70.90 + 735.68 = 806.58\text{ kN}$$
- Check against design load:
  $$U_{dry} = 806.58\text{ kN} > T_{ult} = 650.0\text{ kN} \quad (\mathbf{SAFE \ in \ Dry \ Soil! \ FoS = 1.24})$$

#### Step 3: Uplift Capacity in Submerged Soil ($\theta = 20^{\circ}$)
When fully submerged, water exerts upward buoyancy on both concrete and soil:
- Effective Concrete Weight ($\gamma_c' = 24.0 - 9.81 = 14.19\text{ kN/m}^3$):
  $$W_{conc,sub} = 2.954\text{ m}^3 \cdot 14.19\text{ kN/m}^3 = 41.92\text{ kN}$$
- Frustum volume with $\theta = 20^{\circ}$ ($\tan 20^{\circ} = 0.36397$, $\tan^2 20^{\circ} = 0.13247$):
  $$D_s \cdot B^2 = 14.976\text{ m}^3$$
  $$2 B D_s^2 \tan(20^{\circ}) = 2 \cdot 2.4 \cdot (2.60)^2 \cdot 0.36397 = 4.8 \cdot 6.76 \cdot 0.36397 = 11.810\text{ m}^3$$
  $$\frac{4}{3} D_s^3 \tan^2(20^{\circ}) = 1.3333 \cdot 17.576 \cdot 0.13247 = 3.104\text{ m}^3$$
  $$V_{soil,gross,sub} = 14.976 + 11.810 + 3.104 = 29.890\text{ m}^3$$
  $$V_{soil,net,sub} = 29.890 - 0.650 = 29.240\text{ m}^3$$
- Submerged Soil Weight ($\gamma' = 10.19\text{ kN/m}^3$):
  $$W_{soil,sub} = 29.240\text{ m}^3 \cdot 10.19\text{ kN/m}^3 = 297.96\text{ kN}$$
- Total Submerged Uplift Resistance:
  $$U_{sub} = W_{conc,sub} + W_{soil,sub} = 41.92 + 297.96 = 339.88\text{ kN}$$
- Check against design load:
  $$U_{sub} = 339.88\text{ kN} \ll T_{ult} = 650.0\text{ kN} \implies \mathbf{CATASTROPHIC \ FAILURE! \ (Capacity \ Deficit = 48\%)}$$

#### Step 4: Engineering Diagnosis & Remediation
Submergence reduces uplift capacity by **$57.9\%$** due to the combined effect of Archimedean buoyancy ($\gamma' \approx 0.5 \gamma_{dry}$) and the flattening of the shear failure angle ($\theta$ drops from $30^{\circ}$ to $20^{\circ}$).  
**Remedial Actions:**
1. Enlarge the base pad from $2.4\text{ m}$ to $3.5\text{ m} \times 3.5\text{ m}$, increasing both concrete weight and soil frustum volume.
2. Increase embedment depth from $3.0\text{ m}$ to $4.0\text{ m}$.
3. Or replace with a $600\text{ mm}$ bored cast-in-situ reinforced concrete pile ($12\text{ m}$ depth).

---

## 7. Common Errors and Misconceptions
- **Error:** Sizing transmission tower foundations purely for soil bearing pressure.
  *Correction:* Downward soil bearing capacity is rarely the governing failure mode for lattice towers; **uplift pullout and lateral stub shear govern $>85\%$ of tower foundation designs**.
- **Error:** Neglecting chimney shear-bending failure.
  *Correction:* Tower stubs enter the chimney at an angle ($1:4$ to $1:6$ batter). The horizontal shear component induces heavy flexural bending moments in the chimney neck, requiring substantial vertical reinforcement and shear ties.

---

## 8. Interview Questions & Postgraduate Answers

### Q1: Why are under-reamed piles mandatory in expansive Black Cotton soils per Indian Standards?
**Answer:** Black Cotton soils (predominantly montmorillonite clays) undergo severe volumetric shrinkage during hot dry summers and massive swelling during monsoon rains. This swelling creates upward swelling pressures exceeding $150-300\text{ kPa}$ in the active moisture fluctuation zone (typically the top $2.0-3.5\text{ m}$). A conventional shallow footing would be heaved upward in the monsoon and settle unevenly in summer, tilting the tower out of plumb. An **Under-Reamed Pile** (IS 2911 Part 3) features one or two expanded bulbs ($2.5\times$ shaft diameter) drilled and cast deep in the stable, non-active zone ($>3.5-5.0\text{ m}$). The bulb anchors the pile mechanically against heave, while the active soil slides harmlessly along the smooth upper shaft.

---

## 9. Revision Summary
- Pad & Chimney foundations resist uplift via the gravity of an inverted soil frustum.
- Submergence slashes uplift capacity by $>50\%$ due to buoyancy and reduced failure angle.
- Under-reamed piles anchor structures against expansive clay heave.
- Bored piles are mandatory for soft alluvial river beds and marshlands.
