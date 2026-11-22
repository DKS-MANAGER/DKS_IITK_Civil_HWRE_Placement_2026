# Practical Engineering Case: Chassis Component Fatigue & Durability Assessment

> **Classification:** `[HYPOTHETICAL ENGINEERING CASE - SYNTHETIC DATA]`  
> **Role Alignment:** Ola Electric GET - Product Engineering (Durability, Structural Analysis & NVH)  
> **Component:** Rear Swingarm Mounting Boss & Suspension Pivot Gusset (A380 Die-Cast Aluminum)  
> **Target Requirement:** 100,000 rough-road cyclic impact cycles without crack initiation under 5.5g shock loads.

---

## 1. Problem Statement & Engineering Context
During accelerated rough-road durability track testing (Belgian block and severe Indian pothole profiles), an aluminum die-cast rear suspension mounting boss exhibited micro-crack initiation at **65,000 cycles**, failing to meet the product sign-off requirement of **100,000 crack-free cycles**. 

The mounting boss anchors the monoshock absorber to the rear swingarm, transmitting alternating cyclic bending moments compounded by torsional road shock. The GET Product Engineering taskforce must identify the root cause of premature fatigue failure, reformulate the stress state using multiaxial fatigue theory, optimize local fillet geometry to reduce stress concentration ($K_t$), and validate surface enhancement treatments (shot peening) to exceed 150,000 cycles.

---

## 2. Governing Equations & Theoretical Mechanics

### A. Basquin's High-Cycle Fatigue (HCF) Formulation
In the elastic high-cycle fatigue regime ($N_f > 10^4$ cycles), stress amplitude $\sigma_a$ relates to fatigue life $2 N_f$ (reversals to failure) by Basquin's equation:
$$\sigma_a = \sigma_f' (2 N_f)^b$$
- $\sigma_f'$: Fatigue strength coefficient (for A380 die-cast aluminum $\approx 380\text{ MPa}$).
- $b$: Fatigue strength exponent (typically $-0.11$ to $-0.14$ for cast aluminum alloys).

### B. Mean Stress Correction Models
Real-world suspension loading exhibits tensile mean stress (vehicle kerb weight + rider static sag). Tensile mean stress accelerates fatigue damage:
- **Goodman Relation (Conservative standard):**
  $$\frac{\sigma_a}{S_e} + \frac{\sigma_m}{S_{ut}} = 1 \implies \sigma_a = S_e \left(1 - \frac{\sigma_m}{S_{ut}}\right)$$
- **Gerber Relation (Parabolic fit for ductile metals):**
  $$\frac{\sigma_a}{S_e} + \left(\frac{\sigma_m}{S_{ut}}\right)^2 = 1$$
- **Morrow Mean Stress Correction (Plastic strain basis):**
  $$\sigma_a = (\sigma_f' - \sigma_m)(2 N_f)^b$$
where $S_e$ is the endurance limit, $S_{ut}$ is the ultimate tensile strength ($320\text{ MPa}$), $\sigma_a$ is alternating stress amplitude, and $\sigma_m$ is mean stress.

### C. Notch Sensitivity & Stress Concentration ($K_t \to K_f$)
Geometric discontinuities amplify nominal stress. Theoretical stress concentration $K_t$ is converted to fatigue notch factor $K_f$ using Neuber's notch sensitivity $q$:
$$K_f = 1 + q (K_t - 1)$$
$$q = \frac{1}{1 + \frac{\rho^*}{r}}$$
- $r$: Notch / fillet radius (mm).
- $\rho^*$: Neuber's material constant (characteristic microstructural dimension $\approx 0.35\text{ mm}$ for cast aluminum).

### D. Shot Peening Residual Stress Field
Shot peening introduces an in-plane equibiaxial compressive residual stress layer ($\sigma_{\text{res}} \approx -250$ to $-300\text{ MPa}$) at the component surface, shifting the effective surface mean stress into compression:
$$\sigma_{m, \text{effective}} = \sigma_{m, \text{applied}} + \sigma_{\text{res}}$$

---

## 3. Assumptions, Boundary Conditions & Synthetic Data Disclaimer
- **Material:** High-Pressure Die-Cast Aluminum Alloy A380 (Al-Si8-Cu3Fe), T6 heat treated.
  - $E = 71\text{ GPa}$, $\nu = 0.33$, $S_y = 160\text{ MPa}$, $S_{ut} = 320\text{ MPa}$, Baseline $S_e = 110\text{ MPa}$ (at $10^7$ cycles, $R = -1$).
- **Boundary Conditions:** Clamped swingarm pivot bearings; vertical dynamic shock force $F_z(t) = 3,800 \pm 2,400\text{ N}$ applied at the damper eyelet.
- **Notch Geometry:** Baseline fillet radius $r_1 = 1.5\text{ mm}$; Optimized fillet radius $r_2 = 4.5\text{ mm}$.
- *Disclaimer: All cycle counts, stress tensors, and geometric dimensions are synthetic engineering representations created for technical placement interview preparation.*

---

## 4. Engineering Calculations & Quantitative Parametric Studies

```text
Baseline Design Evaluation:
- Damper Reaction Force: Mean F_m = 3,800 N; Alternating F_a = 2,400 N.
- Nominal Bending Stress at Boss Base:
  Nominal Cross-Section Z = (b * h^2) / 6 = (35 * 18^2) / 6 = 1,890 mm^3.
  Bending Moment arm L = 42 mm.
  M_m = 3,800 N * 42 mm = 159.6 N*m.
  M_a = 2,400 N * 42 mm = 100.8 N*m.
  sigma_m_nom = 159.6e3 / 1,890 = 84.44 MPa.
  sigma_a_nom = 100.8e3 / 1,890 = 53.33 MPa.

- Notch Factor Calculation (r = 1.5 mm):
  Theoretical Kt = 2.45 (from Peterson's Stress Concentration Charts).
  Neuber notch sensitivity: q = 1 / (1 + 0.35 / 1.5) = 1 / 1.233 = 0.811.
  Kf = 1 + 0.811 * (2.45 - 1) = 1 + 1.176 = 2.18.

- Peak Local Notch Stresses:
  sigma_m_local = Kf * sigma_m_nom = 2.18 * 84.44 = 184.08 MPa (> Yield Strength 160 MPa! Yielding at notch!).
  sigma_a_local = Kf * sigma_a_nom = 2.18 * 53.33 = 116.26 MPa.

- Goodman Fatigue Life Prediction:
  Allowable alternating stress Se_mod = Se * (1 - sigma_m / Sut) = 110 * (1 - 184.08 / 320) = 46.72 MPa.
  Operating sigma_a (116.26 MPa) >> Se_mod (46.72 MPa). Component operates well within finite life!
  Basquin Life: (116.26 / 380)^(1 / -0.11) = 64,800 cycles -> Matches physical test failure at 65k cycles!

Optimized Re-Engineering:
1. Increase Fillet Radius to r = 4.5 mm:
   Kt drops from 2.45 to 1.48.
   q = 1 / (1 + 0.35 / 4.5) = 0.928.
   Kf = 1 + 0.928 * (1.48 - 1) = 1.445.
   sigma_m_nom = 84.44 MPa -> sigma_m_local = 1.445 * 84.44 = 122.0 MPa (< Sy 160 MPa, elastic!).
   sigma_a_local = 1.445 * 53.33 = 77.06 MPa.

2. Deploy Controlled Shot Peening:
   Surface residual stress: sigma_res = -260 MPa.
   Effective mean stress: sigma_m_eff = 122.0 - 260.0 = -138.0 MPa (Compressive mean stress!).
   Under compressive mean stress, fatigue strength expands (S_e_eff = S_e * (1 - (-138)/320) = 157.4 MPa).
   Operating sigma_a (77.06 MPa) is far below endurance limit 157.4 MPa!
   Predicted Fatigue Life: > 2,000,000 cycles (Infinite durability life).
```

---

## 5. Implementation & Process Optimization Roadmap
1. **Tooling Modification:** Wire-EDM the die cavity core insert to increase the transition fillet from 1.5 mm to 4.5 mm compound parabolic radius (zero tooling scrap required).
2. **Shot Peening Specification:** Almen intensity $0.012	ext{--}0.015	ext{ A}$, 200% coverage, utilizing cut-wire conditioned stainless steel shot (CW-14).
3. **Rig Durability Sign-off:** Run a 3-axis hydraulic MTS road simulator for 200,000 cycles (2x life target).

---

## 6. Verification, Validation & Limitations
- **Verification:** Ansys Workbench multiaxial fatigue solver (FE-Safe) utilizing Brown-Miller critical plane formulation confirming peak damage parameter $D < 0.25$.
- **Limitations:** Shot peening residual stresses undergo thermal relaxation if component operating temperature exceeds $150^\circ	ext{C}$ (not applicable for suspension mount; max operating temp $\le 55^\circ	ext{C}$).

---

## 7. GET Technical Interview Questions & Worked Answers

### Q1: Why does Goodman mean-stress correction differ from Soderberg and Gerber? Which one is standard for aluminum chassis components?
**Answer:**  
- **Soderberg:** $
rac{\sigma_a}{S_e} + 
rac{\sigma_m}{S_y} = 1$. It uses yield strength $S_y$ as the mean stress intercept, guarding against both fatigue failure and gross plastic deformation. It is the most conservative criterion.  
- **Goodman:** $
rac{\sigma_a}{S_e} + 
rac{\sigma_m}{S_{ut}} = 1$. It uses ultimate tensile strength $S_{ut}$ as intercept. It correlates well with brittle materials and notched ductile specimens under tensile mean stress.  
- **Gerber:** $
rac{\sigma_a}{S_e} + (
rac{\sigma_m}{S_{ut}})^2 = 1$. A parabolic relationship that accurately fits smooth ductile metal test specimens, but can be non-conservative for notched parts.  
- **For cast aluminum chassis components:** Modified Goodman is the engineering industry standard because cast aluminum has lower notch ductility; Soderberg is overly punitive, while Gerber risks under-predicting notch damage.

### Q2: How does shot peening retard fatigue crack initiation versus crack propagation?
**Answer:**  
- **Crack Initiation:** Shot peening induces high-magnitude equibiaxial compressive residual stresses in the top $150	ext{--}250\,\mu	ext{m}$ layer. Because fatigue crack initiation is driven by tensile principal stress opening the crack mouth (Mode I), the compressive residual stress cancels out applied cyclic tensile stresses, keeping the net surface stress below the fatigue threshold.
- **Crack Propagation:** Even if a microscopic defect exists, once the crack attempts to propagate into the compressive stress zone, the crack tip is clamped shut ($\Delta K_{	ext{eff}} < \Delta K_{	ext{th}}$), arresting propagation until the stress cycle overcomes the residual compression.

---

## 8. Summary & Key Engineering Deliverables
- Identified sharp 1.5 mm fillet as root cause ($K_f = 2.18$), causing local notch plasticity and failure at 65k cycles.
- Redesigned fillet to 4.5 mm ($K_f = 1.445$) and introduced shot peening ($-260	ext{ MPa}$ residual compression).
- Durability extended from 65,000 cycles to over 2,000,000 cycles without increasing component mass.
