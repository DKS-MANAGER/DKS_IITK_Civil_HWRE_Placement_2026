# Case Study 5: Vendor Design Review, Non-Conformance Reports (NCRs), and Engineering Approval Rubrics

> **Scope:** Client engineering technical vetting of third-party EPC contractor structural calculations, shop drawings, PLS-TOWER models, and foundation books; 5 fatal Non-Conformance Reports (NCR-01 to NCR-05) and Code 3 Rejection disposition `[STANDARD]` `[OFFICIAL]`.

---

## 1. Engineering Problem Definition
As the Lead Civil/Structural Review Engineer for Reliance New Energy Transmission Infrastructure Division, the candidate must conduct a formal technical audit of a submittal package submitted by EPC contractor "TransGrid EPC Infrastructure Ltd."
- **Submittal Reference:** `RNEL-TL-400-DS-001 (Rev 0)`
- **Project Scope:** $400\text{ kV}$ Double-Circuit Quad-Bundle Power Evacuation Line ($120\text{ km}$ corridor).
- **Submittal Content:** Structural Calculation Book, PLS-TOWER Input/Output Files, Pad & Chimney Foundation Design Calculations, and Conductor Clearance Profile.

The engineering task is to apply systematic audit checklists, detect fatal non-compliances against IS 802, IS 4091, IS 456, and CEA Safety Regulations, draft formal Non-Conformance Reports (NCRs), and assign the appropriate contractual engineering disposition stamp.

---

## 2. EPC Review Protocol & Engineering Disposition Stamps

```
CLIENT ENGINEERING REVIEW PIPELINE:
 [EPC Vendor Submittal] ──► [Completeness Check: Calculations, Criteria, Drawings]
                                      │
 [Technical Red-Flag Audit] ◄─────────┘
   ├─ Audit 1: Wind Loading & Gust Factors (IS 802 Part 1 / Sec 1)
   ├─ Audit 2: Angle Compression Capacity & Slenderness (IS 802 Part 1 / Sec 2)
   ├─ Audit 3: Groundwater Table Buoyancy in Uplift (IS 4091)
   ├─ Audit 4: Two-Way Punching Shear on Base Pads (IS 456)
   └─ Audit 5: Security Condition Broken-Wire Torsion (IS 802)
                                      │
                                      ▼
                      [Formal Contractual Disposition Stamp]
       ┌──────────────────────────────┼──────────────────────────────┐
       ▼                              ▼                              ▼
 [Code 1: Approved]          [Code 2: Approved as Noted]    [Code 3: REJECTED / R&R]
 (Work may proceed)          (Minor typos; proceed)         (Fatal errors; DO NOT PROCEED)
```

---

## 3. Forensic Discovery of 5 Fatal Planted Technical Non-Conformances

---

### Non-Conformance Report 01 (NCR-01): Omission of Height-Dependent Wind Gust Response Factors
- **Item Affected:** Tower Body Aerodynamic Wind Loading Calculation (Submittal Section 2.3).
- **Governing Standard:** **IS 802 (Part 1 / Section 1: 1995) Clause 8.2 & Clause 9.1**.
- **Contractor's Defective Shortcut:** The contractor applied a single, uniform basic wind pressure ($p_d = 1120.0\text{ N/m}^2$) across the entire $50.0\text{ m}$ height of the tower, adopting terrain factor $K_2 = 1.00$ and gust factor $G_t = 1.60$ for all body panels.
- **Forensic Verification & Audit Proof:**
  - Per IS 802 Table 2 (Terrain Category 2), $K_2$ increases from $1.00$ at $10\text{ m}$ to $1.25$ at $50\text{ m}$.
  - Design wind speed at upper cross-arm level ($50\text{ m}$):
    $$V_d = 47.0 \times 1.08 \times 1.25 = 63.45\text{ m/s}$$
    $$p_d = 0.6 \, (63.45)^2 = 2,415.6\text{ N/m}^2$$
  - Per Table 3, the tower body gust response factor at $50\text{ m}$ is $G_t = 2.20$ (not $1.60$).
  - Effective peak wind force at upper cross-arm:
    $$F_{\text{true}} = 2,415.6 \times G_t \times A_e \approx 5,314\text{ N/m}^2 \cdot A_e$$
    $$F_{\text{vendor}} = 1,120.0 \times 1.60 \times A_e \approx 1,792\text{ N/m}^2 \cdot A_e$$
  - **Deficit:** Vendor underestimated top panel wind forces by **$-66.3\%$**, severely under-calculating base overturning moment ($M_T$).

---

### Non-Conformance Report 02 (NCR-02): Overestimation of Angle Compression Capacity via Wrong Buckling Axis
- **Item Affected:** Panel 4 Diagonal Web Bracing Design (Submittal Section 4.6).
- **Governing Standard:** **IS 802 (Part 1 / Section 2: 1992) Clause 6.1.1 & Clause 6.3**.
- **Contractor's Defective Shortcut:** For single-angle diagonal member ISA 90x90x6 ($L = 2600\text{ mm}$), the vendor computed slenderness using the **geometric axis radius of gyration** ($r_x = 27.6\text{ mm}$), claiming $\lambda = 2600 / 27.6 = 94.2$ and capacity $P_{\text{cap}} = 148.0\text{ kN}$.
- **Forensic Verification & Audit Proof:**
  - A single angle connected through one leg by bolts is unrestrained against out-of-plane flexural buckling and must buckle about its **minor principal axis ($r_z = 17.5\text{ mm}$)**.
  - Geometric slenderness: $L / r_z = 2600 / 17.5 = 148.57$.
  - Effective slenderness per IS 802 Clause 6.3:
    $$\lambda_{\text{eff}} = 148.57 > 120 \implies \text{Euler elastic buckling governs!}$$
  - True Critical Buckling Capacity:
    $$F_{cr} = \frac{\pi^2 \cdot 2.0 \times 10^5}{(148.57)^2} = \frac{1.974 \times 10^6}{22073} = 89.43\text{ N/m}^2$$
    $$P_{\text{cap,true}} = 1047\text{ mm}^2 \times 89.43\text{ N/mm}^2 = \mathbf{93.63\text{ kN}}$$
  - **Deficit:** The vendor overstated member capacity by **$+58.1\%$**. Under actual factored load ($P_{\text{demand}} = 125.0\text{ kN}$), the true utilization is $125.0 / 93.63 = \mathbf{133.5\% \implies IMMEDIATE \ BUCKLING \ COLLAPSE}$ `[STANDARD]`.

---

### Non-Conformance Report 03 (NCR-03): Omission of Groundwater Table Buoyancy in Uplift Sizing
- **Item Affected:** Type A Pad-and-Chimney Foundation Sizing (Submittal Section 6.2).
- **Governing Standard:** **IS 4091:1979 Clause 6.3**.
- **Contractor's Defective Shortcut:** The contractor sized the pad footing ($B = 2.40\text{ m}, D = 2.60\text{ m}$) assuming completely dry soil ($\gamma_{\text{bulk}} = 18.0\text{ kN/m}^3$) and dry frustum angle $\theta = 20^\circ$, claiming uplift resistance of $U = 620.0\text{ kN} > T_u = 520.0\text{ kN}$ ($\text{FoS} = 1.19$).
- **Forensic Verification & Audit Proof:**
  - Borehole logs BH-02 and BH-05 record the seasonal high groundwater table at **$0.50\text{ m}$ below ground level**.
  - Submerged frustum angle per IS 4091: **$\theta_{\text{sub}} = 10^\circ$** (not $20^\circ$).
  - Effective submerged soil density: $\gamma_{\text{sub}} = 19.5 - 9.81 = \mathbf{9.69\text{ kN/m}^3}$ (not $18.0\text{ kN/m}^3$).
  - True buoyant uplift resistance:
    $$U_{\text{true}} = W_{\text{soil,sub}} + W_{\text{conc,sub}} = \mathbf{312.4\text{ kN}}$$
  - **Deficit:** True factor of safety is:
    $$\text{FoS} = \frac{312.4\text{ kN}}{520.0\text{ kN}} = \mathbf{0.601 \ll 1.0 \implies CATASTROPHIC \ UPLIFT \ PULLOUT}$$.

---

### Non-Conformance Report 04 (NCR-04): Omission of Two-Way Punching Shear Verification
- **Item Affected:** Foundation Base Pad Structural Thickness (Submittal Section 7.1).
- **Governing Standard:** **IS 456:2000 Clause 31.6.1 & Clause 34.2.4.2**.
- **Contractor's Defective Shortcut:** Sized base pad thickness as $t_p = 350\text{ mm}$ ($d = 280\text{ mm}$) based solely on one-way flexural cantilever bending, completely omitting the two-way punching shear check.
- **Forensic Verification & Audit Proof:**
  - Critical perimeter located at $d/2 = 140\text{ mm}$ from chimney face ($c_w = 600\text{ mm}$):
    $$b_0 = 4 \times (c_w + d) = 4 \times (600 + 280) = 4 \times 880\text{ mm} = 3520\text{ mm}$$
  - Factored downward punch force: $V_{\text{punch}} = C_u - q_{nu}(c_w + d)^2 = 750.0 - 120.0(0.88)^2 = \mathbf{657.1\text{ kN}}$.
  - Nominal Punching Shear Stress:
    $$\tau_{vp} = \frac{V_{\text{punch}}}{b_0 \cdot d} = \frac{657,100\text{ N}}{3520\text{ mm} \times 280\text{ mm}} = \mathbf{0.667\text{ N/mm}^2}$$
  - Permissible Punching Shear Capacity per IS 456 (M25 Concrete):
    $$\tau_{c,\text{allow}} = k_s (0.25 \sqrt{f_{ck}}) = 1.0 \times (0.25 \sqrt{25}) = \mathbf{1.25\text{ N/mm}^2}$$
  - However, under maximum broken-wire security load ($C_u = 1450.0\text{ kN}$ on tension tower), $\tau_{vp} = \mathbf{1.48\text{ N/mm}^2} > 1.25\text{ N/mm}^2$ (**Punching shear failure!** Pad thickness must be increased to at least $t_p = 500\text{ mm}$).

---

### Non-Conformance Report 05 (NCR-05): Omission of Broken-Wire Dynamic Torsion on Cross-Arms
- **Item Affected:** Tower Body Waist Torsion and Cross-Arm Framing (Submittal Section 3.2).
- **Governing Standard:** **IS 802 (Part 1 / Section 1: 1995) Clause 10.2 & Clause 11**.
- **Contractor's Defective Shortcut:** Modeled exclusively symmetrical intact wire load cases, completely omitting the Security Broken-Wire condition.
- **Forensic Verification & Audit Proof:**
  - When one sub-conductor bundle snaps at the top cross-arm tip ($e_x = 7.2\text{ m}$), an unbalanced longitudinal pull $F_L = 0.6 \cdot T_{\text{EDS}} = 66.0\text{ kN}$ is applied.
  - This induces a torsional twisting torque on the tower waist:
    $$T_z = F_L \cdot e_x = 66.0\text{ kN} \times 7.2\text{ m} = \mathbf{475.2\text{ kN}\cdot\text{m}}$$
  - The contractor omitted the **horizontal plan diamond diaphragm** at the waist slope transition. Without a plan diaphragm, the square section possesses near-zero warping stiffness, causing immediate out-of-plane buckling of all 4 leg angles.

---

## 4. Formal Contractual Engineering Action & Disposition Letter

```
================================================================================
RELIANCE NEW ENERGY INFRASTRUCTURE LIMITED - TRANSMISSION ENGINEERING DIVISION
ENGINEERING SUBMITTAL REVIEW TRANSMITTAL
================================================================================
To: TransGrid EPC Infrastructure Ltd.
Submittal Package: RNEL-TL-400-DS-001 (Rev 0) - Tower & Foundation Design Books
Date: 23 November 2026

FINAL DISPOSITION:
  [ ] CODE 1 - APPROVED
  [ ] CODE 2 - APPROVED AS NOTED
  [X] CODE 3 - REVISE AND RESUBMIT (REJECTED)
  [ ] CODE 4 - FOR INFORMATION ONLY

ENGINEERING REMARKS:
The submittal package is REJECTED in its entirety due to five (5) critical non-
conformances compromising structural integrity and public safety:
1. Wind pressures grossly underestimated due to omission of height-dependent K2
   and Gust Factor Gt per IS 802:1995 (NCR-01).
2. Slenderness ratios calculated using incorrect geometric axis rx instead of
   minor principal axis rz, overestimating member capacity by 58% (NCR-02).
3. Foundation uplift sized using dry soil density, ignoring seasonal water table
   buoyancy and producing a real FoS of 0.60 against pullout collapse (NCR-03).
4. Foundation pad thickness deficient in two-way punching shear (NCR-04).
5. Omission of broken-wire longitudinal pull and torsional waist diaphragms (NCR-05).

CONTRACTUAL MANDATE:
- Contractor is directed to withdraw all fabrication shop orders immediately.
- Re-submit full calculation books and revised PLS-TOWER models within 14 days.
================================================================================
```

---

## 5. Technical Interview Questions & Evaluator Rubrics

### Q1: If an EPC contractor claims that calculating angle slenderness about the geometric axis ($r_x$) is acceptable because "the gusset plate provides lateral rotational fixity", how do you technically refute this claim?
**Evaluator Rubric (Marks: 10):**
- **Full Marks (9-10):** Rebuts the claim by citing structural mechanics and IS 802 (Part 1 / Sec 2) Clause 6.3. A standard single-angle web member connected through only one flange by a single line of bolts has eccentricity in two orthogonal planes: (1) out-of-plane eccentricity relative to the gusset plate face, and (2) in-plane eccentricity relative to the unconnected standing leg. The gusset plate provides rotational restraint *only* in the plane of the plate; it provides virtually zero torsional or out-of-plane bending restraint. Consequently, when axial compression is applied, the member twists and buckles about its **weakest minor principal axis ($z-z$ or $v-v$)**, where the radius of gyration is minimal ($r_z \approx 0.2 B \ll r_x \approx 0.31 B$). IS 802 mandates that unless both flanges are securely connected with at least two bolts per flange into rigid framing, slenderness must be evaluated as $\lambda = L/r_z$ with an empirical eccentricity penalty ($\lambda_{\text{eff}} = 28 + 0.75 L/r$). Refusing this leads to premature Euler buckling.
- **Partial Marks (5-8):** States that single angles buckle about $r_z$ and eccentricity must be accounted for, but fails to explain the lack of torsional restraint from thin gusset plates.
- **Fail (<5):** Agrees with the contractor's shortcut.
