# Engineering Numerical Problem Bank
## 30 Fully Worked Step-by-Step Civil Engineering & Site Calculations

> **Scope:** 30 comprehensive, formula-driven numerical problems covering Concrete Mix Design, RCC Slabs, Beams, Columns, Foundations, Formwork Pressures, CPM Float, EVM Metrics, and Billing Deductions.

Total Problems: 30
---

### Problem 1. Target Mean Strength Calculation (IS 10262:2019)
**Difficulty:** Moderate  
**Applicable Standard / Formula:** $f'_m = f_{ck} + 1.65\sigma$ (IS 10262:2019 Clause 4.2)  
**Problem Statement:**  
Calculate the target mean compressive strength ($f'_m$) for M35 grade concrete with an established standard deviation ($\sigma$) of $5.0\text{ MPa}$.

**Key Assumptions & Units:** Standard SI engineering units (MPa, N/mm²). Standard deviation established from more than 30 consecutive test results on site.  
**Step-by-Step Worked Solution:**  
1. Characteristic compressive strength at 28 days: $f_{ck} = 35.0\text{ MPa}$.  
2. Standard deviation: $\sigma = 5.0\text{ MPa}$.  
3. Risk factor / statistical multiplier for 5% defectives: $1.65$.  
4. Target mean strength calculation:  
   $$f'_m = f_{ck} + 1.65\sigma = 35 + 1.65(5.0) = 35 + 8.25 = 43.25\text{ MPa}$$  
*(Note: Per IS 10262:2019 Table 2, target mean strength can also be checked against $f'_m = f_{ck} + X = 35 + 6.5 = 41.5\text{ MPa}$. The higher value of $43.25\text{ MPa}$ governs).*  

**Common Calculation Pitfalls:** Omission of the 1.65 multiplier, using default Table 8 standard deviations when site historical data exists, or confusing characteristic strength with target mean.  
**Practical Site Relevance:** Determines the initial trial mix target for laboratory and RMC batching plant qualification before casting high-rise vertical members.

---

### Problem 2. Dry Volume Material Multiplier for Concrete
**Difficulty:** Easy  
**Applicable Standard / Formula:** Volumetric void displacement equations; CPWD / standard civil engineering estimators.  
**Problem Statement:**  
Explain from first principles why a multiplier of $1.54$ to $1.57$ is applied when calculating dry quantities of cement, sand, and aggregate for $1.0\text{ m}^3$ of wet compacted concrete.

**Key Assumptions & Units:** Compacted wet volume = $1.0\text{ m}^3$. Dry loose aggregates contain void ratios characteristic of Indian quarry materials.  
**Step-by-Step Worked Solution:**  
1. In loose unmixed state, dry coarse aggregate contains approximately $30\%\text{ to }35\%$ interstitial air voids between angular particles.  
2. Dry fine aggregate (river sand / M-sand) contains approximately $20\%\text{ to }25\%$ interstitial voids.  
3. When water is introduced and concrete is vibrated into a dense plastic matrix, fine aggregate grains nestle into the coarse aggregate voids, and cement-water paste fills the micro-voids between sand grains.  
4. Volumetric shrinkage upon wetting and compaction:  
   $$\text{Total Dry Volume Required} \approx 1.0\text{ (dense solid)} + 0.34\text{ (coarse voids)} + 0.20\text{ (fine voids)} = 1.54\text{ m}^3$$  
5. For lean or nominal mixes, this multiplier ranges from $1.52$ to $1.57$ (standard CPWD factor is $1.54$).

**Common Calculation Pitfalls:** Forgetting to convert wet volume to dry volume before applying mix proportions, leading to a ~35% deficit in site material orders.  
**Practical Site Relevance:** Essential for raw material indents, silo capacity planning, and BOQ item rate analysis.

---

### Problem 3. Cement & Aggregate Quantities for 1 cu.m of M20 (1:1.5:3) Concrete
**Difficulty:** Moderate  
**Applicable Standard / Formula:** Nominal proportioning by dry volume; bulk density relationships.  
**Problem Statement:**  
Calculate the weight of cement (in 50 kg bags), volume of sand (in m³ and cft), and volume of coarse aggregate (in m³ and cft) required for $1.0\text{ m}^3$ of nominal mix M20 (1:1.5:3 by volume) concrete.

**Key Assumptions & Units:** Bulk density of cement = $1440\text{ kg/m}^3$; $1\text{ m}^3 = 35.315\text{ cu.ft}$; 1 cement bag = $50\text{ kg} = 0.0347\text{ m}^3$. Dry volume factor = $1.54$.  
**Step-by-Step Worked Solution:**  
1. Dry volume required for $1\text{ m}^3$ wet concrete = $1 \times 1.54 = 1.54\text{ m}^3$.  
2. Sum of nominal volumetric parts = $1 + 1.5 + 3.0 = 5.5$.  
3. Volume of cement = $\frac{1}{5.5} \times 1.54 = 0.28\text{ m}^3$.  
4. Weight of cement = $0.28\text{ m}^3 \times 1440\text{ kg/m}^3 = 403.2\text{ kg}$.  
   $$\text{Number of 50 kg bags} = \frac{403.2}{50} = 8.064 \approx 8.1\text{ bags}$$  
5. Volume of sand = $1.5 \times 0.28 = 0.42\text{ m}^3 = 0.42 \times 35.315 = 14.83\text{ cu.ft (cft)}$.  
6. Volume of coarse aggregate = $3.0 \times 0.28 = 0.84\text{ m}^3 = 0.84 \times 35.315 = 29.66\text{ cu.ft (cft)}$.

**Common Calculation Pitfalls:** Using water-cement ratio directly on volume rather than weight, or using incorrect bulk density for cement.  
**Practical Site Relevance:** Direct site verification for non-structural nominal pours (PCC, kerb casting, encasement).

---

### Problem 4. Free Water-Cement Ratio and Net Water Content
**Difficulty:** Moderate  
**Applicable Standard / Formula:** IS 10262:2019 Clause 5.3 & IS 456 Table 5 moisture adjustments.  
**Problem Statement:**  
An RMC mix uses $380\text{ kg/m}^3$ of cementitious material with a design free water-cement ratio ($w/c$) of $0.40$. Fine aggregate contains $3.0\%$ surface moisture, and coarse aggregate is dry with $1.0\%$ absorption. Batch quantities: Fine aggregate = $700\text{ kg}$, Coarse aggregate = $1150\text{ kg}$. Calculate net batching water to add at the plant.

**Key Assumptions & Units:** Aggregate weights in kg per m³ of concrete. Moisture on fine aggregate is free surface moisture; absorption in coarse aggregate is water absorbed from the mix.  
**Step-by-Step Worked Solution:**  
1. Design total free water:  
   $$W_{\text{free}} = 380\text{ kg} \times 0.40 = 152.0\text{ liters (kg)}$$  
2. Free surface moisture contributed by sand:  
   $$W_{\text{sand}} = 700 \times 0.03 = +21.0\text{ liters}$$  
3. Water absorbed by dry coarse aggregate:  
   $$W_{\text{agg, absorbed}} = 1150 \times 0.01 = -11.5\text{ liters}$$  
4. Net moisture contribution from aggregates:  
   $$\Delta W = +21.0 - 11.5 = +9.5\text{ liters}$$  
5. Net water to add at batching plant:  
   $$W_{\text{batch}} = W_{\text{free}} - \Delta W = 152.0 - 9.5 = 142.5\text{ liters/m}^3$$

**Common Calculation Pitfalls:** Adding surface moisture instead of subtracting it from plant batch water, resulting in high slump, segregation, and reduced 28-day strength.  
**Practical Site Relevance:** Daily calibration of automated batching plant moisture probes, especially after monsoon rainfall.

---

### Problem 5. Cement Bags Required for 100 sq.m of 12mm Plaster (1:4 Mix)
**Difficulty:** Moderate  
**Applicable Standard / Formula:** IS 1200 Part 12; standard Indian plastering consumption constants.  
**Problem Statement:**  
Calculate cement bags and sand volume for $100\text{ m}^2$ of 12mm thick internal plaster (1:4 cement-sand mix), assuming 20% extra volume for joint raking/unevenness and 33% dry volume increase.

**Key Assumptions & Units:** Plaster thickness = $12\text{ mm} = 0.012\text{ m}$. Cement density = $1440\text{ kg/m}^3$. 1 bag = $50\text{ kg}$.  
**Step-by-Step Worked Solution:**  
1. Net wet plaster volume: $V_{\text{net}} = 100 \times 0.012 = 1.20\text{ m}^3$.  
2. Volume with 20% allowance for masonry joints and wastage:  
   $$V_{\text{gross, wet}} = 1.20 \times 1.20 = 1.44\text{ m}^3$$  
3. Dry volume required (add 33% for voids in dry mortar):  
   $$V_{\text{dry}} = 1.44 \times 1.33 = 1.915\text{ m}^3$$  
4. Sum of proportions = $1 + 4 = 5$.  
5. Volume of cement: $V_{\text{cement}} = \frac{1}{5} \times 1.915 = 0.383\text{ m}^3$.  
6. Weight of cement: $0.383 \times 1440 = 551.52\text{ kg}$.  
   $$\text{Bags of cement} = \frac{551.52}{50} = 11.03 \approx 11\text{ bags}$$  
7. Volume of sand: $4 \times 0.383 = 1.532\text{ m}^3 = 1.532 \times 35.315 = 54.1\text{ cu.ft}$.

**Common Calculation Pitfalls:** Omitting either the joint-raking addition or the dry-to-wet expansion factor, resulting in severe material shortages on finishing work fronts.  
**Practical Site Relevance:** Material reconciliation and subcontractor daily quota checks for finishing trades.

---

### Problem 6. Aggregate Combined Flakiness and Elongation Index
**Difficulty:** Easy  
**Applicable Standard / Formula:** IS 383:2016 Clause 5.3 & IS 2386 Part 1.  
**Problem Statement:**  
A 10.0 kg representative sample of coarse aggregate is tested in the site laboratory. Flakiness test yields $1.20\text{ kg}$ of flaky particles. The remaining non-flaky fraction ($8.80\text{ kg}$) is tested on the elongation gauge, yielding $1.50\text{ kg}$ of elongated particles. Calculate the combined flakiness and elongation index and determine code compliance.

**Key Assumptions & Units:** IS 383:2016 permits a maximum combined flakiness and elongation index of $35\%$ for concrete aggregates (or $40\%$ for uncrushed gravel).  
**Step-by-Step Worked Solution:**  
1. Mass of original sample: $M_{\text{total}} = 10.0\text{ kg}$.  
2. Mass of flaky particles: $M_{\text{flake}} = 1.20\text{ kg}$ (Flakiness Index = $\frac{1.2}{10} \times 100 = 12.0\%$).  
3. Mass of elongated particles: $M_{\text{elong}} = 1.50\text{ kg}$.  
4. Combined Index Calculation:  
   $$\text{Combined Index} = \frac{M_{\text{flake}} + M_{\text{elong}}}{M_{\text{total}}} \times 100 = \frac{1.20 + 1.50}{10.0} \times 100 = 27.0\%$$  
5. Evaluation: Since $27.0\% \le 35.0\%$, the aggregate conforms to IS 383:2016 and is **ACCEPTED**.

**Common Calculation Pitfalls:** Testing elongation on the entire 10 kg sample rather than on the non-flaky fraction, or failing to reject quarry shipments $> 35\%$.  
**Practical Site Relevance:** High flakiness increases concrete void ratio, demands extra paste, creates bleeding channels, and degrades pumping performance.

---

### Problem 7. Limiting Depth of Neutral Axis ($x_{u,\max}$)
**Difficulty:** Moderate  
**Applicable Standard / Formula:** IS 456:2000 Clause 38.1 Note: $\frac{x_{u,\max}}{d} = \frac{0.0035}{0.0055 + 0.87 f_y / E_s}$  
**Problem Statement:**  
Calculate the limiting neutral axis depth ratio ($\frac{x_{u,\max}}{d}$) and absolute limiting depth for an effective depth $d = 500\text{ mm}$ for Fe 415, Fe 500, and Fe 550 grade reinforcement steel per IS 456:2000.

**Key Assumptions & Units:** Modulus of elasticity of steel $E_s = 2 \times 10^5\text{ MPa}$; ultimate concrete strain in bending $\epsilon_{cu} = 0.0035$.  
**Step-by-Step Worked Solution:**  
1. Derivation from linear strain profile at ultimate collapse:  
   $$\frac{x_{u,\max}}{d - x_{u,\max}} = \frac{0.0035}{0.87 f_y / E_s + 0.002} \implies \frac{x_{u,\max}}{d} = \frac{0.0035}{0.0055 + 0.87 f_y / 2 \times 10^5}$$  
2. For Fe 415 ($f_y = 415\text{ MPa}$):  
   $$\frac{x_{u,\max}}{d} = \frac{0.0035}{0.0055 + \frac{0.87 \times 415}{2 \times 10^5}} = \frac{0.0035}{0.0055 + 0.001805} = \frac{0.0035}{0.007305} \approx 0.479 \approx 0.48$$  
   $$x_{u,\max} = 0.48 \times 500\text{ mm} = 240.0\text{ mm}$$  
3. For Fe 500 ($f_y = 500\text{ MPa}$):  
   $$\frac{x_{u,\max}}{d} = \frac{0.0035}{0.0055 + \frac{0.87 \times 500}{2 \times 10^5}} = \frac{0.0035}{0.0055 + 0.002175} = \frac{0.0035}{0.007675} \approx 0.456 \approx 0.46$$  
   $$x_{u,\max} = 0.46 \times 500\text{ mm} = 230.0\text{ mm}$$  
4. For Fe 550 ($f_y = 550\text{ MPa}$):  
   $$\frac{x_{u,\max}}{d} = \frac{0.0035}{0.0055 + \frac{0.87 \times 550}{2 \times 10^5}} = \frac{0.0035}{0.0055 + 0.002393} \approx 0.443 \approx 0.44$$  
   $$x_{u,\max} = 0.44 \times 500\text{ mm} = 220.0\text{ mm}$$

**Common Calculation Pitfalls:** Using $0.53d$ (which applies to mild steel Fe 250) for modern high-strength rebar grades like Fe 500D.  
**Practical Site Relevance:** Validates whether site design revisions create brittle, over-reinforced sections that violate ductility requirements.

---

### Problem 8. Moment of Resistance of Singly Reinforced Beam
**Difficulty:** Hard  
**Applicable Standard / Formula:** IS 456:2000 Clause 38.1 & Annex G Clause G-1.1.  
**Problem Statement:**  
A singly reinforced rectangular beam has width $b = 300\text{ mm}$, effective depth $d = 500\text{ mm}$, concrete grade M25 ($f_{ck} = 25\text{ MPa}$), steel Fe 500 ($f_y = 500\text{ MPa}$), reinforced with 4 bars of 20 mm diameter ($A_{st} = 1256.6\text{ mm}^2$). Calculate the factored moment of resistance ($M_u$).

**Key Assumptions & Units:** Singly reinforced section; concrete covers satisfy Table 16; neutral axis within beam section.  
**Step-by-Step Worked Solution:**  
1. Calculate depth of actual neutral axis ($x_u$):  
   $$0.36 f_{ck} b x_u = 0.87 f_y A_{st}$$  
   $$x_u = \frac{0.87 f_y A_{st}}{0.36 f_{ck} b} = \frac{0.87 \times 500 \times 1256.6}{0.36 \times 25 \times 300} = \frac{546621}{2700} = 202.45\text{ mm}$$  
2. Determine limiting neutral axis ($x_{u,\max}$) for Fe 500:  
   $$x_{u,\max} = 0.46 \times d = 0.46 \times 500 = 230.0\text{ mm}$$  
3. Section classification:  
   Since $x_u = 202.45\text{ mm} < x_{u,\max} = 230.0\text{ mm}$, the section is **under-reinforced** (ductile tension failure mode).  
4. Factored Moment of Resistance ($M_u$):  
   $$M_u = 0.87 f_y A_{st} d \left[1 - \frac{A_{st} f_y}{b d f_{ck}}\right]$$  
   $$M_u = (546621 \times 500) \left[1 - \frac{1256.6 \times 500}{300 \times 500 \times 25}\right] = 2.7331 \times 10^8 \left[1 - \frac{628300}{3750000}\right]$$  
   $$M_u = 2.7331 \times 10^8 \times [1 - 0.1675] = 2.7331 \times 10^8 \times 0.8325 = 2.2753 \times 10^8\text{ N-mm} = 227.53\text{ kN-m}$$

**Common Calculation Pitfalls:** Blindly applying limiting moment formula ($M_{u,\lim} = 0.133 f_{ck} b d^2 = 249.4\text{ kN-m}$) to an under-reinforced section, overestimating beam capacity.  
**Practical Site Relevance:** Validates structural capacity when coordinating heavy site construction loading (material staging on suspended beams).

---

### Problem 9. Nominal Shear Stress & Stirrup Spacing
**Difficulty:** Hard  
**Applicable Standard / Formula:** IS 456:2000 Clause 40.1, 40.2, 40.4 & Table 19.  
**Problem Statement:**  
A beam of size $b = 300\text{ mm}$, $d = 500\text{ mm}$ carries a factored shear force $V_u = 150.0\text{ kN}$. Concrete grade is M25. Design shear strength of concrete $\tau_c = 0.50\text{ MPa}$. Using 2-legged 8 mm dia stirrups (Fe 500, $A_{sv} = 2 \times \frac{\pi}{4}(8)^2 = 100.5\text{ mm}^2$), calculate required stirrup spacing and maximum code limit.

**Key Assumptions & Units:** Fe 500 stirrup steel ($f_y = 500\text{ MPa}$); $\tau_{c,\max}$ for M25 is $3.1\text{ MPa}$.  
**Step-by-Step Worked Solution:**  
1. Nominal shear stress ($\tau_v$):  
   $$\tau_v = \frac{V_u}{b d} = \frac{150 \times 10^3\text{ N}}{300 \times 500\text{ mm}^2} = 1.00\text{ MPa}$$  
   Check $\tau_v \le \tau_{c,\max} = 3.1\text{ MPa} \implies 1.00 \le 3.1$ (Section size is ADEQUATE; no compression crushing).  
2. Shear force carried by concrete ($V_{uc}$):  
   $$V_{uc} = \tau_c b d = 0.50 \times 300 \times 500 = 75.0\text{ kN}$$  
3. Shear force to be resisted by stirrups ($V_{us}$):  
   $$V_{us} = V_u - V_{uc} = 150.0 - 75.0 = 75.0\text{ kN} = 75000\text{ N}$$  
4. Calculated Stirrup Spacing ($s_v$):  
   $$s_v = \frac{0.87 f_y A_{sv} d}{V_{us}} = \frac{0.87 \times 500 \times 100.5 \times 500}{75000} = \frac{21858750}{75000} = 291.45\text{ mm}$$  
5. Code Spacing Constraints per IS 456 Clause 26.5.1.5:  
   - $0.75 d = 0.75 \times 500 = 375.0\text{ mm}$  
   - Maximum absolute limit = $300.0\text{ mm}$  
   - Minimum shear reinforcement requirement:  
     $$s_v \le \frac{0.87 f_y A_{sv}}{0.4 b} = \frac{0.87 \times 500 \times 100.5}{0.4 \times 300} = \frac{43717.5}{120} = 364.3\text{ mm}$$  
6. **Design Spacing Selection:** Governing limit is $\min(291.45, 300, 375, 364.3) = 291.45\text{ mm}$.  
   Adopt **2-legged 8 mm dia stirrups @ 250 mm c/c** in the middle zone (or **100 mm c/c** in high-shear end zones per IS 13920).

**Common Calculation Pitfalls:** Neglecting concrete contribution $V_{uc}$, using total shear $V_u$ instead of $V_{us}$, or exceeding the $300\text{ mm}$ or $0.75d$ ceiling.  
**Practical Site Relevance:** Pre-pour inspection of beam shear stirrups prior to concrete sign-off.

---

### Problem 10. Development Length ($L_d$) Calculation (IS 456 cl 26.2.1)
**Difficulty:** Moderate  
**Applicable Standard / Formula:** IS 456:2000 Clause 26.2.1: $L_d = \frac{\phi \sigma_s}{4 \tau_{bd}}$  
**Problem Statement:**  
Calculate the tension development length ($L_d$) for a 20 mm diameter Fe 500D bar embedded in M30 concrete.

**Key Assumptions & Units:** Full design tension stress $\sigma_s = 0.87 f_y$; deformed bars per IS 1786.  
**Step-by-Step Worked Solution:**  
1. Design bond stress ($\tau_{bd}$) for plain bars in M30 concrete (IS 456 Clause 26.2.1.1):  
   $$\tau_{bd, \text{plain}} = 1.50\text{ N/mm}^2\text{ (MPa)}$$  
2. Permissible enhancement for deformed bars (IS 1786 / Fe 500D):  
   Increase by $60\%$:  
   $$\tau_{bd} = 1.50 \times 1.60 = 2.40\text{ N/mm}^2$$  
3. Design stress in tension steel at ultimate limit state:  
   $$\sigma_s = 0.87 f_y = 0.87 \times 500 = 435.0\text{ MPa}$$  
4. Development length calculation:  
   $$L_d = \frac{\phi \sigma_s}{4 \tau_{bd}} = \frac{20 \times 435.0}{4 \times 2.40} = \frac{8700}{9.60} = 906.25\text{ mm} \approx 910\text{ mm}$$  
5. Development length expressed in bar diameters:  
   $$\frac{L_d}{\phi} = \frac{906.25}{20} = 45.31\phi \implies \text{Standard field detailing benchmark is } \mathbf{46\phi\text{ to }50\phi}$$

**Common Calculation Pitfalls:** Forgetting the 60% bond enhancement for HYSD/TMT bars, or confusing tension development length with compression lap length ($L_{d,\text{comp}} = L_d / 1.25$).  
**Practical Site Relevance:** Verifying beam top bar anchorage into column core and column starter lap lengths.

---

### Problem 11. Rebar Unit Weights Verification
**Difficulty:** Easy  
**Applicable Standard / Formula:** Density equation $W = \frac{\pi D^2}{4} \times \rho$; standard formula $W = \frac{D^2}{162.2}\text{ kg/m}$.  
**Problem Statement:**  
Derive the standard steel rebar unit weight formula $W = \frac{D^2}{162.2}\text{ kg/m}$ from density fundamentals, and calculate the theoretical weight of a 12.0 m standard stock length of 16 mm diameter rebar.

**Key Assumptions & Units:** Unit density of structural steel $\rho = 7850\text{ kg/m}^3$; diameter $D$ in mm.  
**Step-by-Step Worked Solution:**  
1. Volume of cylindrical steel bar of diameter $D\text{ (mm)}$ and length $L = 1.0\text{ m} = 1000\text{ mm}$:  
   $$V = \frac{\pi}{4} \left(\frac{D}{1000}\right)^2 \times 1.0 = \frac{\pi D^2}{4 \times 10^6}\text{ m}^3$$  
2. Mass per unit meter ($W$ in kg/m):  
   $$W = V \times \rho = \frac{\pi D^2}{4 \times 10^6} \times 7850 = \frac{7850 \times \pi}{4000000} D^2 = \frac{24661.5}{4000000} D^2 = \frac{D^2}{162.1966} \approx \frac{D^2}{162.2}\text{ kg/m}$$  
3. For $D = 16\text{ mm}$:  
   $$W_{16} = \frac{16^2}{162.2} = \frac{256}{162.2} = 1.5783\text{ kg/m}$$  
4. Total theoretical weight for a 12.0 m commercial stock length:  
   $$\text{Weight}_{12\text{m}} = 1.5783\text{ kg/m} \times 12.0\text{ m} = 18.94\text{ kg}$$

**Common Calculation Pitfalls:** Using 162 instead of 162.2 for precise weighbridge invoicing, or mixing imperial and metric rebar sizes.  
**Practical Site Relevance:** Daily weighbridge reconciliation of incoming steel trailer consignments against mill test certificates.

---

### Problem 12. Bar Bending Schedule (BBS) Cutting Length
**Difficulty:** Easy  
**Applicable Standard / Formula:** IS 2502 Clause 4.2 / SP 34 bend deduction rules.  
**Problem Statement:**  
A simply supported beam has clear span $5000\text{ mm}$, bearing width $300\text{ mm}$ on each side, and clear end cover $25\text{ mm}$. The bottom tensile bar is 20 mm dia, anchored with 90-degree standard hooks at both ends (extension $= 12\phi$). Deduct for two 90-degree bends ($2 \times 2\phi$). Calculate the exact BBS cutting length.

**Key Assumptions & Units:** 90° bend deduction = $2d$; hook leg extension = $12d$.  
**Step-by-Step Worked Solution:**  
1. Total gross beam length:  
   $$L_{\text{beam}} = 5000 + 2(300) = 5600\text{ mm}$$  
2. Straight horizontal length between clear end covers:  
   $$L_{\text{straight}} = 5600 - 2(25) = 5550\text{ mm}$$  
3. Vertical hook extension addition at both ends ($2 \times 12\phi$):  
   $$L_{\text{hooks}} = 2 \times (12 \times 20) = 2 \times 240 = 480\text{ mm}$$  
4. Bend deduction for stretching at two 90-degree bends ($2 \times 2\phi$):  
   $$L_{\text{deduct}} = 2 \times (2 \times 20) = 4 \times 20 = 80\text{ mm}$$  
5. Net BBS Cutting Length:  
   $$\text{Cutting Length} = L_{\text{straight}} + L_{\text{hooks}} - L_{\text{deduct}} = 5550 + 480 - 80 = 5950\text{ mm} = 5.95\text{ m}$$

**Common Calculation Pitfalls:** Forgetting bend deductions, causing rebar legs to protrude beyond formwork face and leading to cover block rejection.  
**Practical Site Relevance:** BBS yard cutting supervision to eliminate re-cutting and rebar scrap wastage.

---

### Problem 13. Column Short Axial Capacity (IS 456 cl 39.3)
**Difficulty:** Hard  
**Applicable Standard / Formula:** IS 456:2000 Clause 39.3: $P_u = 0.40 f_{ck} A_c + 0.67 f_y A_{sc}$  
**Problem Statement:**  
A short braced tied column of cross-section $400\text{ mm} \times 400\text{ mm}$ is cast with M30 concrete and reinforced with 8 bars of 20 mm diameter (Fe 500, $A_{sc} = 8 \times 314.16 = 2513.3\text{ mm}^2$). Calculate factored pure axial load capacity ($P_u$).

**Key Assumptions & Units:** Minimum eccentricity $e_{\min} \le 0.05D$ satisfied; short column ($L_{ex}/D < 12$).  
**Step-by-Step Worked Solution:**  
1. Gross column area ($A_g$):  
   $$A_g = 400 \times 400 = 160000\text{ mm}^2$$  
2. Net concrete area ($A_c$):  
   $$A_c = A_g - A_{sc} = 160000 - 2513.3 = 157486.7\text{ mm}^2$$  
3. Reinforcement percentage check:  
   $$p = \frac{2513.3}{160000} \times 100 = 1.57\% \quad (0.8\% \le p \le 4.0\%, \text{OK})$$  
4. Factored axial load capacity ($P_u$):  
   $$P_u = 0.40 f_{ck} A_c + 0.67 f_y A_{sc}$$  
   $$P_u = 0.40(30)(157486.7) + 0.67(500)(2513.3)$$  
   $$P_u = 1889840.4\text{ N} + 841955.5\text{ N} = 2731795.9\text{ N} \approx 2731.8\text{ kN}$$

**Common Calculation Pitfalls:** Using gross area $A_g$ instead of net concrete area $A_c$, or forgetting the factor of safety built into coefficients (0.40 and 0.67).  
**Practical Site Relevance:** Validating whether column sections can support temporary tower crane collar reaction forces.

---

### Problem 14. Minimum Eccentricity Check for Column
**Difficulty:** Moderate  
**Applicable Standard / Formula:** IS 456:2000 Clause 25.4: $e_{\min} = \frac{L}{500} + \frac{D}{30} \ge 20\text{ mm}$  
**Problem Statement:**  
A column has section $b = 300\text{ mm}$, $D = 500\text{ mm}$, and unsupported height $L = 3600\text{ mm}$. Check the minimum design eccentricity about both principal axes per IS 456:2000.

**Key Assumptions & Units:** Dimensions in mm; check against absolute $20.0\text{ mm}$ minimum.  
**Step-by-Step Worked Solution:**  
1. Minimum eccentricity about major axis ($e_{\min, x}$ with lateral dimension $D = 500\text{ mm}$):  
   $$e_{\min, x} = \frac{L}{500} + \frac{D}{30} = \frac{3600}{500} + \frac{500}{30} = 7.20 + 16.67 = 23.87\text{ mm}$$  
   Since $23.87\text{ mm} > 20.0\text{ mm}$, adopt $e_{\min, x} = \mathbf{23.87\text{ mm}}$.  
2. Minimum eccentricity about minor axis ($e_{\min, y}$ with lateral dimension $b = 300\text{ mm}$):  
   $$e_{\min, y} = \frac{L}{500} + \frac{b}{30} = \frac{3600}{500} + \frac{300}{30} = 7.20 + 10.00 = 17.20\text{ mm}$$  
   Since $17.20\text{ mm} < 20.0\text{ mm}$, the absolute code floor applies: adopt $e_{\min, y} = \mathbf{20.00\text{ mm}}$.

**Common Calculation Pitfalls:** Forgetting the $20\text{ mm}$ mandatory floor and adopting $17.2\text{ mm}$, which is non-compliant.  
**Practical Site Relevance:** Ensuring site formwork out-of-plumb alignment does not induce unplanned secondary moments beyond design allowances.

---

### Problem 15. Lateral Pressure on Vertical Formwork
**Difficulty:** Moderate  
**Applicable Standard / Formula:** CIRIA Report 108 / ACI 347R formwork lateral pressure formulation.  
**Problem Statement:**  
A shear wall of height $H = 3.6\text{ m}$ is poured with concrete density $\gamma = 25\text{ kN/m}^3$ at rate of placement $R = 2.0\text{ m/hr}$ and ambient concrete temperature $T = 25^\circ\text{C}$. Calculate maximum lateral formwork pressure ($P_{\max}$) and compare against hydrostatic limit.

**Key Assumptions & Units:** $R$ in m/hr; $T$ in °C; $H$ in m; $P$ in kN/m² (kPa).  
**Step-by-Step Worked Solution:**  
1. Hydrostatic pressure envelope (full liquid head):  
   $$P_{\text{hydro}} = \gamma H = 25\text{ kN/m}^3 \times 3.6\text{ m} = 90.0\text{ kN/m}^2$$  
2. Semi-empirical dynamic pressure equation (CIRIA 108 / ACI 347 for walls with $R \le 2.1\text{ m/hr}$):  
   $$P_{\max} = C_1 \left[7.2 + \frac{785 R}{T + 17.8}\right] \approx 25 + \frac{720 R}{T + 17.8}$$  
   $$P_{\max} = 25 + \frac{720 \times 2.0}{25 + 17.8} = 25 + \frac{1440}{42.8} = 25 + 33.64 = 58.64\text{ kN/m}^2$$  
3. Hydrostatic ceiling check:  
   Since $P_{\max} = 58.64\text{ kN/m}^2 < P_{\text{hydro}} = 90.0\text{ kN/m}^2$, the governing design lateral pressure is **$58.64\text{ kN/m}^2$** (approx $58.6\text{ kPa}$).

**Common Calculation Pitfalls:** Assuming full hydrostatic pressure for slow pours, leading to overly expensive formwork ties, or ignoring temperature drops during winter casting.  
**Practical Site Relevance:** Determining tie-rod diameter and spacing (e.g. Doka / Peri wall shutters) to prevent wall form blowouts.

---

### Problem 16. Beam Prop Load Calculation
**Difficulty:** Easy  
**Applicable Standard / Formula:** Tributary area load distribution; IS 456 Clause 11 dead & live construction load combinations.  
**Problem Statement:**  
A $150\text{ mm}$ thick RCC slab is supported on formwork props spaced in a uniform $1.2\text{ m} \times 1.2\text{ m}$ square grid. Formwork self-weight is $0.40\text{ kN/m}^2$, and construction live load (workers + equipment) is $2.00\text{ kN/m}^2$. Calculate total working load supported by each individual prop.

**Key Assumptions & Units:** Concrete density = $25\text{ kN/m}^3$; tributary area per prop = $1.2 \times 1.2 = 1.44\text{ m}^2$.  
**Step-by-Step Worked Solution:**  
1. Slab self-weight:  
   $$w_{\text{slab}} = 0.15\text{ m} \times 25\text{ kN/m}^3 = 3.75\text{ kN/m}^2$$  
2. Formwork dead load:  
   $$w_{\text{form}} = 0.40\text{ kN/m}^2$$  
3. Staging construction live load:  
   $$w_{\text{live}} = 2.00\text{ kN/m}^2$$  
4. Total combined working load per unit area:  
   $$w_{\text{total}} = 3.75 + 0.40 + 2.00 = 6.15\text{ kN/m}^2$$  
5. Tributary area per prop:  
   $$A_{\text{trib}} = 1.20\text{ m} \times 1.20\text{ m} = 1.44\text{ m}^2$$  
6. Total working axial load per prop:  
   $$P_{\text{prop}} = w_{\text{total}} \times A_{\text{trib}} = 6.15\text{ kN/m}^2 \times 1.44\text{ m}^2 = 8.856\text{ kN} \approx \mathbf{8.86\text{ kN}}$$  
*(Check: Standard heavy-duty Acrow props have safe working load capacity of $15\text{ to }20\text{ kN}$; hence $8.86\text{ kN}$ is safe).*

**Common Calculation Pitfalls:** Forgetting construction live load or concrete dynamic impact factor, leading to prop buckling.  
**Practical Site Relevance:** Formwork staging stability audit before issuing pre-pour clearance.

---

### Problem 17. Formwork Stripping Strength Verification
**Difficulty:** Easy  
**Applicable Standard / Formula:** IS 456:2000 Clause 11.3 & site cube strength verification protocols.  
**Problem Statement:**  
An M30 grade concrete floor slab spanning up to $4.5\text{ m}$ specification requires concrete to achieve at least $70\% f_{ck}$ before soffit formwork props can be safely stripped (IS 456:2000 Clause 11.3 Table 1 requires minimum 7 days). Three field-cured 7-day cube specimens yield compressive strengths of $22.5\text{ MPa}$, $21.0\text{ MPa}$, and $23.5\text{ MPa}$. Can props be stripped?

**Key Assumptions & Units:** Grade M30 ($f_{ck} = 30.0\text{ MPa}$); field-cured specimens cured under identical ambient conditions as the slab.  
**Step-by-Step Worked Solution:**  
1. Required threshold strength:  
   $$f_{\text{req}} = 0.70 \times f_{ck} = 0.70 \times 30.0 = 21.0\text{ MPa}$$  
2. Mean compressive strength of field-cured cubes:  
   $$f_{\text{mean}} = \frac{22.5 + 21.0 + 23.5}{3} = \frac{67.0}{3} = 22.33\text{ MPa}$$  
3. Individual specimen check:  
   Lowest individual cube = $21.0\text{ MPa} \ge 21.0\text{ MPa}$ threshold.  
4. **Engineering Verdict:** Both mean strength ($22.33\text{ MPa} > 21.0\text{ MPa}$) and all individual cube strengths meet the requirement. Props can **SAFELY BE STRIPPED** per IS 456 Clause 11.3.

**Common Calculation Pitfalls:** Testing standard water-tank cured cubes instead of field-cured cubes, or stripping when only mean passes but an individual specimen failed significantly.  
**Practical Site Relevance:** Daily site sign-off for de-shuttering suspended slabs in Mivan cycles.

---

### Problem 18. Deflection Check for Slab Formwork Joists
**Difficulty:** Moderate  
**Applicable Standard / Formula:** Timber beam elastic deflection $\delta = \frac{5 w L^4}{384 E I}$; allowable deflection limit $\le L/360$.  
**Problem Statement:**  
A timber shuttering joist spans $L = 1.2\text{ m}$ under a uniformly distributed working load $w = 5.0\text{ kN/m} = 5.0\text{ N/mm}$. Modulus of elasticity $E = 10^4\text{ MPa}$, moment of inertia $I = 1.2 \times 10^7\text{ mm}^4$. Check whether the joist satisfies the allowable deflection limit of $L / 360$.

**Key Assumptions & Units:** Simply supported span; $L = 1200\text{ mm}$; $w = 5.0\text{ N/mm}$; $E = 10000\text{ N/mm}^2$.  
**Step-by-Step Worked Solution:**  
1. Calculate actual elastic mid-span deflection ($\delta$):  
   $$\delta = \frac{5 w L^4}{384 E I} = \frac{5 \times 5.0 \times (1200)^4}{384 \times 10000 \times (1.2 \times 10^7)}$$  
   Numerator: $25.0 \times 2.0736 \times 10^{12} = 5.184 \times 10^{13}\text{ N-mm}^3$.  
   Denominator: $384 \times 10000 \times 1.2 \times 10^7 = 4.608 \times 10^{13}\text{ N-mm}^3$.  
   $$\delta = \frac{5.184 \times 10^{13}}{4.608 \times 10^{13}} = 1.125\text{ mm}$$  
2. Permissible deflection limit per IS 456 / shuttering standards:  
   $$\delta_{\text{allow}} = \frac{L}{360} = \frac{1200\text{ mm}}{360} = 3.33\text{ mm}$$  
3. Evaluation:  
   Since $\delta = 1.125\text{ mm} \le \delta_{\text{allow}} = 3.33\text{ mm}$, the timber joist is **ADEQUATE and COMPLIANT**.

**Common Calculation Pitfalls:** Mixing units (m with mm), resulting in deflections off by orders of magnitude.  
**Practical Site Relevance:** Preventing slab soffit sagging and surface waviness in exposed concrete ceilings.

---

### Problem 19. Net Safe Bearing Capacity (SBC) from Terzaghi Formula
**Difficulty:** Hard  
**Applicable Standard / Formula:** Terzaghi general bearing capacity equation for strip footing: $q_{nu} = c N_c + q(N_q - 1) + 0.5 \gamma B N_\gamma$.  
**Problem Statement:**  
A continuous strip footing of width $B = 2.0\text{ m}$ is founded at depth $D_f = 1.5\text{ m}$ in cohesive-frictional soil with unit weight $\gamma = 18.0\text{ kN/m}^3$, cohesion $c = 10.0\text{ kN/m}^2$, bearing capacity factors $N_c = 14.8$, $N_q = 6.4$, $N_\gamma = 5.4$. Adopting a factor of safety $\text{FOS} = 3.0$, calculate the net safe bearing capacity ($q_{ns}$).

**Key Assumptions & Units:** General shear failure mode; water table deep below footing base; units in kN, m, kPa.  
**Step-by-Step Worked Solution:**  
1. Surcharge at foundation base level:  
   $$q = \gamma D_f = 18.0\text{ kN/m}^3 \times 1.5\text{ m} = 27.0\text{ kN/m}^2$$  
2. Net ultimate bearing capacity ($q_{nu}$):  
   $$q_{nu} = c N_c + q(N_q - 1) + 0.5 \gamma B N_\gamma$$  
   Term 1 (cohesion): $10.0 \times 14.8 = 148.0\text{ kN/m}^2$.  
   Term 2 (surcharge): $27.0 \times (6.4 - 1.0) = 27.0 \times 5.4 = 145.8\text{ kN/m}^2$.  
   Term 3 (wedge weight): $0.5 \times 18.0 \times 2.0 \times 5.4 = 97.2\text{ kN/m}^2$.  
   $$q_{nu} = 148.0 + 145.8 + 97.2 = 391.0\text{ kN/m}^2$$  
3. Net Safe Bearing Capacity ($q_{ns}$):  
   $$q_{ns} = \frac{q_{nu}}{\text{FOS}} = \frac{391.0}{3.0} = \mathbf{130.33\text{ kN/m}^2\text{ (kPa)}}$$

**Common Calculation Pitfalls:** Dividing gross ultimate capacity $q_u$ by FOS and failing to subtract soil surcharge, or using gross safe instead of net safe.  
**Practical Site Relevance:** Foundation bearing verification during raft footing excavation inspections.

---

### Problem 20. Pile Group Capacity Calculation
**Difficulty:** Hard  
**Applicable Standard / Formula:** Converse-Labarre group efficiency equation $\eta = 1 - \frac{\theta}{90}\left[\frac{(n-1)m + (m-1)n}{m n}\right]$.  
**Problem Statement:**  
A group of 9 bored cast-in-situ friction piles is arranged in a square $3 \times 3$ grid ($m = 3, n = 3$). Each pile has diameter $D = 0.60\text{ m}$, individual ultimate capacity $Q_u = 800.0\text{ kN}$, and center-to-center spacing $s = 1.80\text{ m} = 3D$. Using the Converse-Labarre formula, calculate the pile group capacity ($Q_g$).

**Key Assumptions & Units:** Uniform pile grid; spacing $s = 1.80\text{ m}$; angle $\theta = \arctan(D/s)$ in degrees.  
**Step-by-Step Worked Solution:**  
1. Calculate angle subtended by adjacent piles:  
   $$\theta = \arctan\left(\frac{D}{s}\right) = \arctan\left(\frac{0.6}{1.8}\right) = \arctan(0.3333) = 18.435^\circ$$  
2. Number of rows and columns: $m = 3, n = 3, m n = 9$.  
3. Calculate geometric term:  
   $$\frac{(n-1)m + (m-1)n}{m n} = \frac{(2 \times 3) + (2 \times 3)}{9} = \frac{6 + 6}{9} = \frac{12}{9} = 1.3333$$  
4. Calculate group efficiency ($\eta$):  
   $$\eta = 1 - \frac{18.435}{90} \times 1.3333 = 1 - (0.20483 \times 1.3333) = 1 - 0.2731 = 0.7269 \approx 0.727$$  
5. Pile group capacity ($Q_g$):  
   $$Q_g = \eta \times n_{\text{total}} \times Q_u = 0.7269 \times 9 \times 800.0\text{ kN} = \mathbf{5233.7\text{ kN}} \approx 5234.4\text{ kN}$$

**Common Calculation Pitfalls:** Assuming 100% group efficiency for closely spaced friction piles in cohesive soils.  
**Practical Site Relevance:** Validating pile group design when site obstruction forces pile re-positioning.

---

### Problem 21. Raft Foundation Contact Pressure
**Difficulty:** Easy  
**Applicable Standard / Formula:** Net foundation contact pressure $q_{\text{net}} = q_{\text{gross}} - \gamma D_f$.  
**Problem Statement:**  
A residential tower has a total dead plus service live load of $80000\text{ kN}$. The raft foundation footprint is $25.0\text{ m} \times 20.0\text{ m}$. Foundation founding depth is $D_f = 4.0\text{ m}$ below existing ground level in soil with $\gamma = 18.0\text{ kN/m}^3$. Calculate the gross and net foundation contact pressure.

**Key Assumptions & Units:** Uniform load distribution across rigid raft slab; water table below raft soffit.  
**Step-by-Step Worked Solution:**  
1. Raft footprint area ($A$):  
   $$A = 25.0\text{ m} \times 20.0\text{ m} = 500.0\text{ m}^2$$  
2. Gross foundation contact pressure ($q_{\text{gross}}$):  
   $$q_{\text{gross}} = \frac{P_{\text{total}}}{A} = \frac{80000\text{ kN}}{500.0\text{ m}^2} = 160.0\text{ kN/m}^2\text{ (kPa)}$$  
3. Overburden surcharge relief from excavated soil:  
   $$q_{\text{relief}} = \gamma \times D_f = 18.0\text{ kN/m}^3 \times 4.0\text{ m} = 72.0\text{ kN/m}^2$$  
4. Net foundation contact pressure applied to subgrade:  
   $$q_{\text{net}} = q_{\text{gross}} - q_{\text{relief}} = 160.0 - 72.0 = \mathbf{88.0\text{ kN/m}^2\text{ (kPa)}}$$

**Common Calculation Pitfalls:** Comparing gross contact pressure directly against net safe bearing capacity, which falsely indicates over-stressing.  
**Practical Site Relevance:** Compensated foundation principle utilized in high-rise deep basement design.

---

### Problem 22. Tremie Concrete Volume for Pile Borehole
**Difficulty:** Easy  
**Applicable Standard / Formula:** Cylinder volume equation $V = \frac{\pi D^2}{4} H$; overbreak factor multiplication.  
**Problem Statement:**  
A bored cast-in-situ foundation pile has design borehole diameter $800\text{ mm} = 0.80\text{ m}$ and length $24.0\text{ m}$. Due to soil bulging and tremie placement overbreak, assume a $15\%$ overbreak allowance. Calculate the total required concrete order volume.

**Key Assumptions & Units:** Borehole diameter $D = 0.80\text{ m}$; depth $H = 24.0\text{ m}$.  
**Step-by-Step Worked Solution:**  
1. Theoretical cylindrical pile volume:  
   $$V_{\text{theor}} = \frac{\pi \times (0.80)^2}{4} \times 24.0 = 0.50265 \times 24.0 = 12.064\text{ m}^3$$  
2. Add $15\%$ overbreak factor ($1.15$ multiplier):  
   $$V_{\text{order}} = 12.064\text{ m}^3 \times 1.15 = \mathbf{13.87\text{ m}^3}$$  
3. Concrete truck ordering: Order three transit mixers (two 6.0 m³ + one 2.0 m³ batch, or two 7.0 m³ loads).

**Common Calculation Pitfalls:** Failing to account for overbreak in soft soils, resulting in the tremie pipe running dry mid-pour and creating a cold joint defect.  
**Practical Site Relevance:** Tremie pour management during deep piling execution.

---

### Problem 23. CPM Float Calculation (Total Float & Free Float)
**Difficulty:** Moderate  
**Applicable Standard / Formula:** Total Float $\text{TF} = \text{LS} - \text{ES} = \text{LF} - \text{EF}$; Free Float $\text{FF} = \min(\text{ES}_{\text{succ}}) - \text{EF}$.  
**Problem Statement:**  
Activity B has duration $D = 6\text{ days}$. Its preceding activity finishes on Day 4. Its successor activity has an early start of Day 15. Activity B has a late finish constraint of Day 18. Calculate Early Start (ES), Early Finish (EF), Late Start (LS), Late Finish (LF), Total Float (TF), and Free Float (FF).

**Key Assumptions & Units:** Calendar working days; start of project at Day 0.  
**Step-by-Step Worked Solution:**  
1. Early dates forward pass:  
   $$\text{ES} = 4\text{ days}$$  
   $$\text{EF} = \text{ES} + D = 4 + 6 = 10\text{ days}$$  
2. Late dates backward pass:  
   $$\text{LF} = 18\text{ days}$$  
   $$\text{LS} = \text{LF} - D = 18 - 6 = 12\text{ days}$$  
3. Total Float (TF):  
   $$\text{TF} = \text{LS} - \text{ES} = 12 - 4 = \mathbf{8\text{ days}} \quad (\text{or } \text{LF} - \text{EF} = 18 - 10 = 8\text{ days})$$  
4. Free Float (FF):  
   $$\text{FF} = \min(\text{ES}_{\text{succ}}) - \text{EF} = 15 - 10 = \mathbf{5\text{ days}}$$

**Common Calculation Pitfalls:** Confusing Total Float with Free Float; Total Float consumption affects successor activities, whereas Free Float does not.  
**Practical Site Relevance:** Evaluating subcontractor delay requests without jeopardizing downstream finishing trades.

---

### Problem 24. Critical Path Crashing Cost Slope
**Difficulty:** Hard  
**Applicable Standard / Formula:** Cost slope formula: $\text{Cost Slope} = \frac{C_c - C_n}{D_n - D_c}$.  
**Problem Statement:**  
Activity A lies on the project critical path. Under normal conditions, it has a duration of 10 days at a direct cost of Rs. 50,000. It can be crashed to 7 days by deploying a double labor shift at an accelerated cost of Rs. 74,000. Calculate the cost slope per day compressed.

**Key Assumptions & Units:** Linear relationship between time compression and direct cost acceleration; direct costs in INR.  
**Step-by-Step Worked Solution:**  
1. Normal parameters: $D_n = 10\text{ days}$, $C_n = \text{Rs. } 50,000$.  
2. Crash parameters: $D_c = 7\text{ days}$, $C_c = \text{Rs. } 74,000$.  
3. Time savings: $\Delta D = D_n - D_c = 10 - 7 = 3\text{ days}$.  
4. Marginal cost increase: $\Delta C = C_c - C_n = 74,000 - 50,000 = \text{Rs. } 24,000$.  
5. Cost Slope per day:  
   $$\text{Cost Slope} = \frac{\Delta C}{\Delta D} = \frac{24,000}{3} = \mathbf{\text{Rs. } 8,000\text{ per day}}$$

**Common Calculation Pitfalls:** Dividing total crash cost by crash duration rather than incremental differences, obscuring the marginal compression cost.  
**Practical Site Relevance:** Selecting the cheapest critical path activities to crash during milestone recovery planning.

---

### Problem 25. Schedule Variance & SPI (Earned Value Management)
**Difficulty:** Moderate  
**Applicable Standard / Formula:** Project Management Institute (PMI) EVM Equations: $\text{SV} = \text{EV} - \text{PV}$, $\text{CV} = \text{EV} - \text{AC}$, $\text{SPI} = \frac{\text{EV}}{\text{PV}}$, $\text{CPI} = \frac{\text{EV}}{\text{AC}}$.  
**Problem Statement:**  
At the end of Month 2 (Day 60), a project status audit reports: Planned Value ($\text{PV}$) = Rs. 1.20 Crores, Earned Value ($\text{EV}$) = Rs. 1.05 Crores, and Actual Cost ($\text{AC}$) = Rs. 1.15 Crores. Calculate Schedule Variance (SV), Cost Variance (CV), Schedule Performance Index (SPI), and Cost Performance Index (CPI).

**Key Assumptions & Units:** Monetary amounts in Crores INR; dimensionless indices rounded to 3 decimal places.  
**Step-by-Step Worked Solution:**  
1. Schedule Variance (SV):  
   $$\text{SV} = \text{EV} - \text{PV} = 1.05 - 1.20 = -\mathbf{0.15\text{ Crores (-Rs. 15 Lakhs)}} \implies \text{Behind schedule}$$  
2. Cost Variance (CV):  
   $$\text{CV} = \text{EV} - \text{AC} = 1.05 - 1.15 = -\mathbf{0.10\text{ Crores (-Rs. 10 Lakhs)}} \implies \text{Over budget}$$  
3. Schedule Performance Index (SPI):  
   $$\text{SPI} = \frac{\text{EV}}{\text{PV}} = \frac{1.05}{1.20} = \mathbf{0.875} \quad (< 1.0 \implies \text{Progressing at 87.5\% of planned velocity})$$  
4. Cost Performance Index (CPI):  
   $$\text{CPI} = \frac{\text{EV}}{\text{AC}} = \frac{1.05}{1.15} = \mathbf{0.913} \quad (< 1.0 \implies \text{Getting 91.3 paise of value per Rupee spent})$$

**Common Calculation Pitfalls:** Calculating SV as PV - EV, which reverses the sign and incorrectly shows a behind-schedule project as positive.  
**Practical Site Relevance:** Executive Monthly Progress Report (MPR) KPI generation for the Regional Project Head.

---

### Problem 26. Three-Point PERT Duration & Variance
**Difficulty:** Moderate  
**Applicable Standard / Formula:** Program Evaluation and Review Technique: $t_e = \frac{t_o + 4 t_m + t_p}{6}$; $\sigma = \frac{t_p - t_o}{6}$; $\text{Variance } \sigma^2 = \left(\frac{t_p - t_o}{6}\right)^2$.  
**Problem Statement:**  
A complex foundation excavation activity in fractured rock has three duration estimates: Optimistic time ($t_o$) = 4 days, Most likely time ($t_m$) = 7 days, and Pessimistic time ($t_p$) = 16 days. Calculate the expected duration ($t_e$), standard deviation ($\sigma$), and variance ($\sigma^2$).

**Key Assumptions & Units:** Activity duration modeled as a Beta distribution.  
**Step-by-Step Worked Solution:**  
1. Expected activity duration ($t_e$):  
   $$t_e = \frac{t_o + 4 t_m + t_p}{6} = \frac{4 + 4(7) + 16}{6} = \frac{4 + 28 + 16}{6} = \frac{48}{6} = \mathbf{8.0\text{ days}}$$  
2. Standard deviation of duration ($\sigma$):  
   $$\sigma = \frac{t_p - t_o}{6} = \frac{16 - 4}{6} = \frac{12}{6} = \mathbf{2.0\text{ days}}$$  
3. Activity variance ($\sigma^2$):  
   $$\text{Variance } \sigma^2 = (2.0)^2 = \mathbf{4.0\text{ days}^2}$$

**Common Calculation Pitfalls:** Taking a simple unweighted arithmetic mean $\frac{4 + 7 + 16}{3} = 9.0$ instead of the weighted PERT formulation giving $4\times$ weight to most likely.  
**Practical Site Relevance:** Schedule risk modeling for weather-dependent monsoon earthworks and deep foundation packages.

---

### Problem 27. Concrete Quantity Take-Off for Slab with Cutouts
**Difficulty:** Easy  
**Applicable Standard / Formula:** Solid geometry volume take-off; IS 1200 Part 2 deduction conventions.  
**Problem Statement:**  
A high-rise typical floor slab has gross dimensions $20.0\text{ m} \times 12.0\text{ m}$ and thickness $0.15\text{ m} = 150\text{ mm}$. The floor plate includes two elevator core shaft cutouts measuring $2.20\text{ m} \times 2.00\text{ m}$ each. Calculate net concrete volume to pour.

**Key Assumptions & Units:** Dimensions in meters; volume in cubic meters ($m^3$).  
**Step-by-Step Worked Solution:**  
1. Gross slab volume:  
   $$V_{\text{gross}} = 20.0\text{ m} \times 12.0\text{ m} \times 0.15\text{ m} = 36.00\text{ m}^3$$  
2. Cutout volume deduction (2 shafts):  
   $$A_{\text{cutout}} = 2.20\text{ m} \times 2.00\text{ m} = 4.40\text{ m}^2$$  
   $$V_{\text{cutout}} = 2 \times (4.40\text{ m}^2 \times 0.15\text{ m}) = 2 \times 0.66\text{ m}^3 = 1.32\text{ m}^3$$  
3. Net concrete volume:  
   $$V_{\text{net}} = V_{\text{gross}} - V_{\text{cutout}} = 36.00 - 1.32 = \mathbf{34.68\text{ m}^3}$$

**Common Calculation Pitfalls:** Omitting shaft cutouts from concrete indents, causing excess RMC deliveries and waste dumping penalties.  
**Practical Site Relevance:** Daily pre-pour concrete batch indenting for high-rise floor casting.

---

### Problem 28. Steel Reinforcement Estimation from Rule of Thumb
**Difficulty:** Easy  
**Applicable Standard / Formula:** Empirical structural engineering steel coefficients ($kg/m^3$ of concrete).  
**Problem Statement:**  
A residential high-rise building has a total superstructure reinforced concrete volume of $2500\text{ m}^3$. Using an industry standard residential frame benchmark of $110\text{ kg/m}^3$ of steel reinforcement, estimate the net theoretical steel tonnage required and the total procurement indent allowing for $2.5\%$ scrap/cutting wastage.

**Key Assumptions & Units:** $1\text{ Metric Tonne (MT)} = 1000\text{ kg}$; allowable scrap wastage $= 2.5\%$.  
**Step-by-Step Worked Solution:**  
1. Theoretical net steel reinforcement required:  
   $$W_{\text{theor}} = 2500\text{ m}^3 \times 110\text{ kg/m}^3 = 275000\text{ kg} = \mathbf{275.0\text{ MT}}$$  
2. Allowable cutting scrap wastage at $2.5\%$:  
   $$W_{\text{scrap}} = 275.0\text{ MT} \times 0.025 = \mathbf{6.875\text{ MT}}$$  
3. Total procurement order quantity:  
   $$W_{\text{procure}} = W_{\text{theor}} + W_{\text{scrap}} = 275.0 + 6.875 = \mathbf{281.875\text{ MT}}$$

**Common Calculation Pitfalls:** Applying the scrap allowance as a deduction rather than an addition to procurement indents.  
**Practical Site Relevance:** Long-lead procurement indents for secondary steel mills (Tata Tiscon, JSW Steel, SAIL).

---

### Problem 29. IS 1200 Plaster Opening Deduction Rules
**Difficulty:** Easy  
**Applicable Standard / Formula:** IS 1200 (Part 12): 1976 (Reaffirmed 2020) Clause 3.2.  
**Problem Statement:**  
A partition wall of length $6.0\text{ m}$ and height $3.0\text{ m}$ is plastered on both faces. It contains one window opening measuring $1.20\text{ m} \times 1.50\text{ m}$ ($1.80\text{ m}^2$). Calculate the net billable plastering area for both faces per IS 1200 Part 12 rules.

**Key Assumptions & Units:** Wall plastered on both sides; opening area = $1.80\text{ m}^2$.  
**Step-by-Step Worked Solution:**  
1. Area of opening: $1.20 \times 1.50 = 1.80\text{ m}^2$.  
2. Applicable IS 1200 Part 12 Clause 3.2 Deduction Classification:  
   - Opening $\le 0.5\text{ m}^2$: No deduction; no addition for jambs.  
   - Opening between $0.5\text{ m}^2$ and $3.0\text{ m}^2$: Deduct for **one face only**; no addition for jambs, sills, or soffits.  
   - Opening $> 3.0\text{ m}^2$: Deduct for both faces; measure jambs/soffits separately.  
3. Gross plaster area for both wall faces:  
   $$A_{\text{gross}} = 2 \times (6.0\text{ m} \times 3.0\text{ m}) = 2 \times 18.0 = 36.00\text{ m}^2$$  
4. Deduction per IS 1200 (one face only since $0.5 < 1.80 \le 3.0$):  
   $$A_{\text{deduct}} = 1.80\text{ m}^2$$  
5. Net billable plastering area:  
   $$A_{\text{net}} = A_{\text{gross}} - A_{\text{deduct}} = 36.00 - 1.80 = \mathbf{34.20\text{ m}^2}$$

**Common Calculation Pitfalls:** Deducting the window opening from both faces, which deprives the contractor of labor compensation for edging and corner beading.  
**Practical Site Relevance:** Auditing finishing subcontractor measurement sheets and preventing contractor billing disputes.

---

### Problem 30. Contractor Running Account (RA) Bill Net Payable
**Difficulty:** Moderate  
**Applicable Standard / Formula:** Contract agreement billing conditions; Section 194C Income Tax Act; Section 51 CGST Act; BOCW Welfare Cess Act 1996.  
**Problem Statement:**  
A civil contractor submits Running Account (RA) Bill #5 for gross certified work of Rs. 40,00,000.  
- Contractual terms: Retention money = $5\%$, Mobilization advance recovery = $10\%$.  
- Statutory withholdings: TDS under Section 194C = $2\%$ (Corporate contractor), GST TDS under Section 51 = $2\%$ ($1\%$ CGST + $1\%$ SGST), Labour Welfare Cess under BOCW Act = $1\%$.  
Calculate the net payable certified amount released to the contractor, clearly annotating statutory and contractual bases.

**Key Assumptions & Units:** Corporate entity contractor; contract value $> \text{Rs. } 2.5\text{ Lakhs}$; all rates applied per signed contract and current Indian statutes. Note that deductions are contract-dependent and statutory, not universal constants.  
**Step-by-Step Worked Solution:**  
1. Gross certified work executed:  
   $$\text{Gross Bill Amount} = \text{Rs. } 40,00,000$$  
2. Contractual Recoveries:  
   - Retention Money ($5\%$ per contract agreement):  
     $$40,00,000 \times 0.05 = \text{Rs. } 2,00,000$$  
   - Mobilization Advance Recovery ($10\%$ pro-rata per contract):  
     $$40,00,000 \times 0.10 = \text{Rs. } 4,00,000$$  
   - Subtotal after contract recoveries:  
     $$40,00,000 - 2,00,000 - 4,00,000 = \text{Rs. } 34,00,000$$  
3. Statutory Tax Withholdings:  
   - TDS under Section 194C Income Tax Act ($2\%$ on gross):  
     $$40,00,000 \times 0.02 = \text{Rs. } 80,000$$  
   - GST TDS under Section 51 CGST Act ($2\%$ on taxable value):  
     $$40,00,000 \times 0.02 = \text{Rs. } 80,000$$  
   - Labour Welfare Cess under BOCW Act 1996 ($1\%$ on gross):  
     $$40,00,000 \times 0.01 = \text{Rs. } 40,000$$  
   - Total statutory deductions:  
     $$80,000 + 80,000 + 40,000 = \text{Rs. } 2,00,000$$  
4. Net Certified Amount Payable:  
   $$\text{Net Payable} = \text{Subtotal} - \text{Total Statutory Deductions} = 34,00,000 - 2,00,000 = \mathbf{\text{Rs. } 32,00,000}$$  
   *(Summary: Out of Rs. 40,00,000 gross executed work, Rs. 6,00,000 is retained/recovered contractually, Rs. 2,00,000 is remitted to statutory authorities, and Rs. 32,00,000 is disbursed to the contractor's bank account).*

**Common Calculation Pitfalls:** Deducting TDS or GST TDS from the subtotal instead of the gross bill value, or confusing individual TDS (1%) with corporate contractor TDS (2%).  
**Practical Site Relevance:** Core responsibility of the Assistant Manager Civil Execution in certifying monthly contractor payments.
