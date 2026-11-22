# Case Study 3: Quality Non-Conformance & Remediation
## Honeycombing at Industrial Equipment Pedestal: NCR, 5-Why Analysis & Repair

[![Case Study](https://img.shields.io/badge/Case%20Study-03-blue.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/09_case-studies/qaqc-ncr.md)
[![Focus](https://img.shields.io/badge/Focus-QA%2FQC%20%7C%20NCR%20Protocol-orange.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/04_quality-and-safety/qaqc.md)
[![JD Link](https://img.shields.io/badge/JD%20Responsibility-3%2C%205%2C%2013-green.svg)](file:///c:/Users/divya/OneDrive/Documents/GitHub/DKS_IITK_Civil_HWRE_Placement_2026/04_company-prep/company-specific-prep/shimizu-corporation-india-engineer-civil/01_company-and-role/jd-to-preparation-matrix.md)

---

## 1. Non-Conformance Incident Description

Following formwork stripping of a reinforced concrete equipment pedestal ($1500 \times 1500 \times 1200$ mm height supporting a machine baseplate), extensive structural honeycombing is discovered on the south-east corner:
- Exposed reinforcement: 4 main 25 mm $\phi$ vertical bars and 3 stirrup ties are visible with zero concrete matrix covering them.
- Defect dimensions: 450 mm width, 600 mm height, and penetrating 80 to 110 mm deep into the structural core.
- The concrete subcontractor's mason is caught preparing an unapproved sand-cement mortar mix to plaster over and conceal the defect before client inspection.

---

## 2. Immediate Site Actions & Quarantine

1. **Immediate Intervention:** Stop the mason immediately. Forbid any cosmetic plastering or unauthorized covering of structural voids.
2. **Quarantine:** Cordon off the pedestal with red danger tape and post a physical sign: **"WORK UNDER REJECTION / NCR PENDING - DO NOT LOAD"**.
3. **Formal NCR Issuance:** Issue Non-Conformance Report `NCR-CIV-2026-018` to the subcontractor within 4 hours, detailing photos, grid coordinates, and date of stripping.

---

## 3. Root Cause Analysis: The 5-Why Investigation

```
Problem: Major honeycombing (110 mm depth) on equipment pedestal SE corner.
  Why 1: Why did mortar fail to fill around rebar?
         -> Coarse aggregate bridged across the rebar cage, blocking concrete flow.
  Why 2: Why did aggregate bridge?
         -> The subcontractor used a 60 mm heavy needle vibrator which could not penetrate the 45 mm clear space between rebar ties.
  Why 3: Why was a 60 mm needle used instead of a 35 mm needle?
         -> The site's only 35 mm needle broke during the night shift and was not replaced.
  Why 4: Why was work continued with a broken tool?
         -> The subcontractor supervisor prioritized finishing the pour before shift change over vibration quality.
  Why 5: Why did Shimizu supervision fail to catch this during the pour?
         -> The night shift pour checklist was signed off without physically checking vibrator needle diameters at the work front.
```

---

## 4. Engineering Method Statement for Remediation

1. **Chipping & Surface Preparation:**
   - Hack all unsound, loose aggregate using light pneumatic chisels ($<2.5$ kg) or hand hammers until sound, hard aggregate is reached.
   - Chip concrete behind exposed rebar by at least **20 mm clear space** to ensure full rebar encapsulation.
   - Cut defect perimeter edges square (minimum 15 mm vertical shoulder); feather edges are strictly forbidden.
2. **Cleaning & Surface Saturating:**
   - Clean the cavity with high-pressure oil-free water jet ($150$ bar) to remove dust; blow dry with compressed air.
   - Maintain surface in a Saturated Surface Dry (SSD) condition for 2 hours.
3. **Bonding Bridge Application:**
   - Apply a solvent-free structural epoxy bonding agent (ASTM C881 Type II) uniformly over the concrete and exposed steel.
4. **Microconcrete Packing:**
   - While the epoxy bridge is tacky, install rigid shuttering and pour a high-strength, dual-shrinkage-compensated structural microconcrete (compressive strength $\ge 50 \text{ N/mm²}$ at 28 days).
   - Lightly tap formwork to ensure zero air entrapment.
5. **Curing & NDT Verification:**
   - Moist cure under wet burlap for 7 days.
   - Perform Ultrasonic Pulse Velocity (UPV) across the repaired zone to verify full monolithic integration ($UPV > 4.2 \text{ km/s}$). Close NCR upon client QC approval.
