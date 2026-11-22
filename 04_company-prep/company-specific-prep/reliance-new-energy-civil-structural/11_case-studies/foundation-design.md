# Case Study 3: Tower Foundation Failure in Coastal Saline Soil & 3-Bored Pile Redesign

> **Scope:** Forensic investigation of a 400 kV EHV tension tower foundation failure in soft coastal marine clay / saline mudflats, inverted frustum uplift collapse mechanisms, and complete deep foundation redesign using a 3-bored cast-in-situ pile group per leg per IS 2911 `[STANDARD]` `[OFFICIAL]`.

---

## 1. Engineering Problem Definition
During severe cyclonic weather along the coastal Gulf of Kutch mudflats, a $400\text{ kV}$ Double-Circuit Type D Tension Tower (line deviation $45^\circ$) experienced severe foundation distress. Post-storm inspection revealed:
- The windward front leg (Leg 1) suffered $48\text{ mm}$ upward heave (pullout displacement).
- The companion leeward rear leg (Leg 3) suffered $72\text{ mm}$ plunging settlement.
- The tower body exhibited a permanent out-of-plumb tilt of $1:115$ (exceeding the IS 5613 statutory limit of $1:360$).
- Concentric shear rupture fissures appeared on the mudflat surface around the windward pad footing.

The engineering team must isolate the geotechnical failure mechanism, prove that the existing shallow pad-and-chimney footing was structurally unviable under submerged saline conditions, and design a compliant deep foundation using bored cast-in-situ concrete piles.

---

## 2. Geotechnical Soil Stratigraphy & Subsoil Properties

```
SUBGRADE STRATIGRAPHY (BOREHOLE BH-04):
 Depth (m)
   +0.0 m ────────────────────── Ground Level / High Water Level (HWL = +0.0 m)
          Layer 1: Soft Coastal Saline Marine Clay
          - Saturated Unit Weight: gamma_sat = 16.8 kN/m3 (gamma' = 6.99 kN/m3)
          - Undrained Shear Strength: cu = 18.0 kPa, SPT N = 2
  -11.0 m ──────────────────────
          Layer 2: Medium Dense Silty Sand
          - Unit Weight: gamma_sat = 19.2 kN/m3 (gamma' = 9.39 kN/m3)
          - Friction Angle: phi = 32 deg, SPT N = 22
  -16.5 m ──────────────────────
          Layer 3: Very Dense Sandy Gravel / Bedrock Matrix
          - Unit Weight: gamma_sat = 20.5 kN/m3 (gamma' = 10.69 kN/m3)
          - Friction Angle: phi = 38 deg, SPT N > 50
  -24.0 m ────────────────────── End of Borehole
```

### Factored Tower Leg Reactions (Security Condition per IS 802):
- Factored Ultimate Uplift: $T_u = 980.0\text{ kN}$
- Factored Ultimate Compression: $C_u = 1250.0\text{ kN}$
- Factored Transverse Leg Shear: $V_u = 160.0\text{ kN}$

---

## 3. Forensic Analysis: Collapse of Existing Pad-and-Chimney Footing

### 3.1 Dimensions of Failed Footing
- Base Pad: $B = 3.20\text{ m} \times 3.20\text{ m}$, Thickness $t_p = 0.50\text{ m}$
- Chimney: $c_w = 0.70\text{ m} \times 0.70\text{ m}$, Height $H_c = 2.50\text{ m}$
- Total Foundation Depth: $D = 3.00\text{ m}$
- Soil Height Above Pad: $D_s = 2.50\text{ m}$

### 3.2 Inverted Frustum Uplift Calculation (IS 4091:1979)
In coastal mudflats, the water table reaches ground level ($HWL = +0.0\text{ m}$).
- Submerged Frustum Angle: $\mathbf{\theta_{\text{sub}} = 10^\circ}$ ($\tan 10^\circ = 0.1763$)
- Frustum Top Width:
  $$B_{\text{top}} = B + 2 \cdot D_s \cdot \tan(10^\circ) = 3.20 + 2(2.50)(0.1763) = 3.20 + 0.882 = \mathbf{4.082\text{ m}}$$
- Gross Frustum Volume:
  $$V_{\text{gross}} = \frac{D_s}{3} \left[ B^2 + B_{\text{top}}^2 + B \cdot B_{\text{top}} \right]$$
  $$B^2 = (3.20)^2 = 10.240\text{ m}^2$$
  $$B_{\text{top}}^2 = (4.082)^2 = 16.663\text{ m}^2$$
  $$B \cdot B_{\text{top}} = 3.20 \times 4.082 = 13.062\text{ m}^2$$
  $$V_{\text{gross}} = \frac{2.50}{3} [10.240 + 16.663 + 13.062] = 0.8333 \times 39.965 = \mathbf{33.303\text{ m}^3}$$
- Net Soil Volume (deducting chimney $0.70 \times 0.70 \times 2.50 = 1.225\text{ m}^3$):
  $$V_{\text{soil}} = 33.303 - 1.225 = \mathbf{32.078\text{ m}^3}$$
- Effective Submerged Soil Density:
  $$\gamma' = \gamma_{\text{sat}} - \gamma_w = 16.8 - 9.81 = \mathbf{6.99\text{ kN/m}^3}$$
- Resisting Buoyant Soil Weight:
  $$W_{\text{soil}}' = 32.078\text{ m}^3 \times 6.99\text{ kN/m}^3 = \mathbf{224.22\text{ kN}}$$
- Resisting Buoyant Concrete Footing Weight:
  $$V_{\text{pad}} = 3.20 \times 3.20 \times 0.50 = 5.120\text{ m}^3$$
  $$V_{\text{chimney}} = 0.70 \times 0.70 \times 2.50 = 1.225\text{ m}^3$$
  $$V_{\text{conc}} = 5.120 + 1.225 = 6.345\text{ m}^3$$
  $$\gamma_{c}' = 24.0 - 9.81 = 14.19\text{ kN/m}^3$$
  $$W_{\text{conc}}' = 6.345 \times 14.19 = \mathbf{90.04\text{ kN}}$$
- Total Resisting Uplift Capacity:
  $$U_{\text{total}} = W_{\text{soil}}' + W_{\text{conc}}' = 224.22 + 90.04 = \mathbf{314.26\text{ kN}}$$
- **Forensic Failure Metric:**
  $$\text{Factor of Safety against Uplift} = \frac{U_{\text{total}}}{T_u} = \frac{314.26\text{ kN}}{980.00\text{ kN}} = \mathbf{0.321 \ll 1.0}$$
- **Root Cause Conclusion:** The contractor deployed a dry-soil inland pad-and-chimney design. Submergence slashed effective soil density from $18.0\text{ kN/m}^3$ to $6.99\text{ kN/m}^3$ and contracted the frustum angle from $20^\circ$ to $10^\circ$, causing a **$68\%$ capacity deficit** and precipitating complete uplift pullout `[STANDARD]`.

---

## 4. Deep Foundation Redesign: 3-Bored Pile Group per Leg (IS 2911:2010)

```
3-BORED PILE GROUP GEOMETRY (PER LEG):
                        Pile 1 (Apex)
                            (O)
                           /   \
                          /  s  \
                         /       \
                        /    +    \  Centroid (Tower Leg Stub)
                       /           \
                      (O)─────────(O)
                    Pile 2   s    Pile 3

 Pile Diameter D = 600 mm (0.60 m)
 Pile Spacing s = 3.0 D = 1.80 m
 Pile Length L = 18.0 m (Terminating in Dense Gravel Bedrock)
 Pile Cap: Rigid Triangular Cap (Thickness t = 900 mm, M35 Concrete)
```

---

### 4.1 Ultimate Tension (Uplift) Capacity per Pile per IS 2911 (Part 1 / Sec 2)
Uplift is resisted entirely by skin friction along the pile shaft plus buoyant pile self-weight:
$$Q_{t,\text{ult}} = Q_s + W_p'$$
$$Q_s = \sum \pi \cdot D \cdot L_i \cdot f_{s,i}$$

#### 1. Layer 1: Soft Marine Clay ($0.0\text{ m}$ to $11.0\text{ m}$, $L_1 = 11.0\text{ m}$):
- Undrained adhesion factor for soft clay: $\alpha = 0.65$
- Shaft unit friction: $f_{s1} = \alpha \cdot c_u = 0.65 \times 18.0\text{ kPa} = 11.70\text{ kPa}$
- Surface Area: $A_{s1} = \pi \times 0.60 \times 11.0 = 20.735\text{ m}^2$
- Friction Capacity:
  $$Q_{s1} = 20.735\text{ m}^2 \times 11.70\text{ kN/m}^2 = \mathbf{242.60\text{ kN}}$$

#### 2. Layer 2: Medium Dense Sand ($11.0\text{ m}$ to $16.5\text{ m}$, $L_2 = 5.5\text{ m}$, $\phi = 32^\circ$):
- Earth pressure coefficient under tension: $K_s = 0.70$
- Interface friction: $\delta = 0.75 \phi = 24.0^\circ \implies \tan\delta = 0.4452$
- Effective vertical overburden stress at layer midpoint ($z = 13.75\text{ m}$):
  $$\bar{\sigma}_v' = (11.0 \times 6.99) + (2.75 \times 9.39) = 76.89 + 25.82 = 102.71\text{ kPa}$$
- Shaft unit friction:
  $$f_{s2} = K_s \cdot \bar{\sigma}_v' \cdot \tan\delta = 0.70 \times 102.71 \times 0.4452 = 32.01\text{ kPa}$$
- Surface Area: $A_{s2} = \pi \times 0.60 \times 5.5 = 10.367\text{ m}^2$
- Friction Capacity:
  $$Q_{s2} = 10.367\text{ m}^2 \times 32.01\text{ kN/m}^2 = \mathbf{331.85\text{ kN}}$$

#### 3. Layer 3: Dense Gravel Stratum ($16.5\text{ m}$ to $18.0\text{ m}$, $L_3 = 1.5\text{ m}$, $\phi = 38^\circ$):
- $K_s = 0.85$, $\delta = 28.5^\circ \implies \tan\delta = 0.543$
- Effective overburden at midpoint ($z = 17.25\text{ m}$):
  $$\bar{\sigma}_v' = 76.89 + (5.5 \times 9.39) + (0.75 \times 10.69) = 76.89 + 51.65 + 8.02 = 136.56\text{ kPa}$$
- Shaft unit friction:
  $$f_{s3} = 0.85 \times 136.56 \times 0.543 = 63.03\text{ kPa}$$
- Surface Area: $A_{s3} = \pi \times 0.60 \times 1.5 = 2.827\text{ m}^2$
- Friction Capacity:
  $$Q_{s3} = 2.827\text{ m}^2 \times 63.03\text{ kN/m}^2 = \mathbf{178.19\text{ kN}}$$

#### 4. Total Shaft Skin Friction:
$$Q_s = Q_{s1} + Q_{s2} + Q_{s3} = 242.60 + 331.85 + 178.19 = \mathbf{752.64\text{ kN}}$$

#### 5. Buoyant Pile Self-Weight ($W_p'$):
$$V_p = \frac{\pi}{4} (0.60)^2 \times 18.0 = 0.2827 \times 18.0 = 5.089\text{ m}^3$$
$$W_p' = 5.089 \times (24.0 - 9.81) = 5.089 \times 14.19 = \mathbf{72.21\text{ kN}}$$

#### 6. Ultimate Single Pile Uplift Capacity:
$$Q_{t,\text{ult}} = Q_s + W_p' = 752.64 + 72.21 = \mathbf{824.85\text{ kN}}$$

---

### 4.2 3-Pile Group Uplift Capacity & Efficiency Check
Using the Converse-Labarre group efficiency formulation for a 3-pile triangular group with $s/D = 1.80/0.60 = 3.0$:
$$\theta_{\text{group}} = \arctan\left(\frac{D}{s}\right) = \arctan\left(\frac{0.60}{1.80}\right) = \arctan(0.3333) = 18.43^\circ$$
$$\eta = 1 - \theta_{\text{group}} \left[ \frac{(n-1)m + (m-1)n}{90 \cdot m \cdot n} \right] \approx \mathbf{0.865}$$

- **Ultimate Pile Group Uplift Capacity:**
  $$Q_{\text{group},\text{ult}} = 3 \times Q_{t,\text{ult}} \times \eta = 3 \times 824.85\text{ kN} \times 0.865 = \mathbf{2,140.5\text{ kN}}$$
- **Factor of Safety against Factored Uplift ($T_u = 980.0\text{ kN}$):**
  $$\text{FoS} = \frac{Q_{\text{group},\text{ult}}}{T_u} = \frac{2,140.5\text{ kN}}{980.0\text{ kN}} = \mathbf{2.184 \ge 2.0 \quad [SAFE]}$$

---

### 4.3 Compression Capacity Check (End Bearing + Shaft Friction)
In compression, the dense gravel stratum provides massive end-bearing:
$$q_b = 9 \cdot c + \bar{\sigma}_v' \cdot N_q = 0 + (144.5 \times 60) \approx 8,670\text{ kPa}$$
$$Q_b = \frac{\pi}{4} (0.60)^2 \times 8,670 = 0.2827 \times 8,670 = \mathbf{2,451.0\text{ kN}}$$
- Ultimate Single Pile Compression:
  $$Q_{c,\text{ult}} = Q_s + Q_b = 752.64 + 2451.0 = \mathbf{3,203.6\text{ kN}}$$
- 3-Pile Group Compression Capacity:
  $$Q_{\text{group},c} = 3 \times 3203.6 \times 0.90 = \mathbf{8,649.7\text{ kN}} \gg C_u = 1250.0\text{ kN} \quad (\text{FoS } > 6.9)$$

---

### 4.4 Lateral Load & Ground-Line Deflection Verification (IS 2911 Appendix C)
- Factored Lateral Shear per Leg: $V_u = 160.0\text{ kN} \implies 53.33\text{ kN}$ per pile.
- Characteristic pile length $T = (E_p I_p / \eta_h)^{1/5} = 2.45\text{ m}$.
- Ground-line lateral deflection under working load:
  $$y_0 = \frac{V \cdot T^3}{12 \cdot E_p I_p} \approx \mathbf{3.4\text{ mm}} \le 5.0\text{ mm} \quad \mathbf{[PASSED]}$$

---

## 5. Technical Interview Questions & Evaluator Rubrics

### Q1: Why is skin friction capacity in uplift lower than skin friction in downward compression for driven or bored piles?
**Evaluator Rubric (Marks: 10):**
- **Full Marks (9-10):** Explains three fundamental geotechnical mechanisms:
  1. **Poisson's Ratio Lateral Contraction:** Under tensile uplift, axial elongation causes the pile diameter to shrink laterally ($\Delta D = -\nu \epsilon_{ax} D$). This pulls the pile surface away from the borehole wall, reducing normal effective contact stress ($\sigma_r'$). Under compression, the pile dilates laterally, increasing normal stress.
  2. **Direction of Soil Shear Stresses:** In uplift, vertical shear stresses acting downward on the soil induce negative dilatancy and reduce confining pressure in granular soils.
  3. **End Bearing Relief:** In bored piles, upward movement relieves base residual stresses, decreasing mean effective stress in the lower shaft zone. Consequently, IS 2911 mandates reducing allowable shaft friction in uplift to $70\% - 80\%$ of compressive shaft friction.
- **Partial Marks (5-8):** Mentions Poisson's effect or that the pile gets thinner, but omits confining stress reduction or codal reduction factors.
- **Fail (<5):** Claims friction is identical regardless of load direction.
