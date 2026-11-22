# Case Study 5: Synthetic Vendor Structural Drawing Audit

> **Scope:** Auditing a vendor-submitted 400 kV tower structural shop detail drawing, identifying non-conformances, and issuing official review comments `[PRACTICE]`.

---

## 1. Submitted Vendor Documentation Details
- **Vendor:** M/s Synthetic Power Towers Pvt. Ltd. (EPC Fabricator).
- **Document Title:** Shop Detail Drawing & Member Schedule for 400 kV D/C Suspension Tower (Type A).
- **Drawing Number:** SPT-RNEL-400-DA-001 (Rev 0).

---

## 2. Technical Audit Findings & Non-Conformance Report (NCR)

| Finding # | Drawing Detail / Feature Audited | Discrepancy Identified | Governing Standard Clause | Severity & Review Action |
|---|---|---|---|---|
| **NCR-01** | Cross-Arm Tip Coordinates | Phase-to-tower air clearance under $45^\circ$ wind swing shows $2.70\text{ m}$. | IS 5613 & CEA Reg. 58 mandate minimum electrical air clearance $\ge 3.05\text{ m}$ for 400 kV. | **CRITICAL:** Electrical flashover hazard. Cross-arm must be lengthened by $450\text{ mm}$. |
| **NCR-02** | Bottom Leg Member Section | Drawing specifies ISA $130\times 130\times 10$ in Grade E250. Approved structural calculation sheet mandates ISA $150\times 150\times 12$. | Unauthorized section down-gauging violates IS 802 member capacity checks. | **CRITICAL:** Unsafe under design compression. Revert to approved section. |
| **NCR-03** | Bolt Pitch on Diagonal Gusset | Pitch spacing detailed as $42\text{ mm}$ for M20 Grade 5.6 bolts. | IS 802 (Part 1/Sec 2) Cl. 8 mandates minimum pitch $p \ge 2.5 d = 50.0\text{ mm}$. | **MAJOR:** Plate shear tear-out risk. Revise pitch to $50\text{ mm}$. |
| **NCR-04** | Hot-Dip Galvanizing Mass | Drawing note specifies minimum average coating mass of $460\text{ g/m}^2$. | Project specification for coastal Jamnagar mandates $\ge 610\text{ g/m}^2$ ($86\ \mu\text{m}$) per IS 4759. | **MAJOR:** Severe atmospheric corrosion hazard. Revise note. |

---

## 3. Official Review Determination & Transmittal Notice

**Official Status:** **STATUS C (REVISE AND RESUBMIT)**
- **Transmittal Remark:** "Drawing SPT-RNEL-400-DA-001 Rev 0 is **REJECTED / RETURNED FOR RESUBMISSION** due to critical violations of statutory CEA electrical air clearance limits and unauthorized structural steel down-gauging. Fabrication is strictly prohibited until Rev 1 is reviewed and approved."
