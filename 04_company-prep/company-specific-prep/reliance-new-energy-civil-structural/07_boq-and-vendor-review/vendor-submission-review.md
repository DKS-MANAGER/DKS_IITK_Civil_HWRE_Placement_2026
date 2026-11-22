# Vendor Technical Submission Review & Quality Audit

> **Scope:** Methodical engineering review of fabricator structural drawings, member schedules, Mill Test Certificates (MTC), foundation drawings, and comment classification `[JD]`.

---

## 1. The Vendor Document Review Workflow

In transmission projects, the civil/structural engineer reviews technical packages submitted by EPC contractors and tower fabricators:

```
[Vendor Submission] ──► [Engineering Audit] ──► [Issue Status Code & NCR]
 (Drawings, Calcs,       - Compliance with IS codes - Status A: Approved
  MTC, BBS, Weld WPS)     - Tower clear dimensions   - Status B: Approved as Noted
                          - Steel grade (E250/E350)  - Status C: Revise & Resubmit
                          - Bolt edge distances      - Status D: Rejected
```

---

## 2. Technical Drawing & Document Audit Checklist

When reviewing a vendor's transmission tower submission, check these seven critical items:
1. **Geometric Clearances:** Verify that cross-arm tip coordinates and insulator hanger attachments maintain mandatory CEA ground and electrical clearances.
2. **Angle Section Specifications:** Check that angle sizes (e.g., ISA $150\times 150\times 12$) match the approved structural calculation sheet and do not show unauthorized down-gauging.
3. **Bolt Pitch & Edge Distances:** Verify that bolt spacing complies with IS 802:
   - Pitch $p \ge 2.5 \cdot d_{bolt}$.
   - Edge distance $e \ge 1.5 \cdot d_{hole}$ (sheared edge) or $1.25 \cdot d_{hole}$ (rolled edge).
4. **Mill Test Certificate (MTC) Verification:**
   - Confirm chemical composition ($\text{C} \le 0.22\%$, $\text{Mn} \le 1.50\%$, $\text{S, P} \le 0.045\%$, Carbon Equivalent $CE \le 0.42$ for weldability).
   - Verify mechanical properties ($f_y \ge 250\text{ MPa}$ for E250, $f_y \ge 350\text{ MPa}$ for E350; elongation $\ge 23\%$).
5. **Galvanizing Thickness Reports:** Verify zinc coating mass $\ge 610\text{ g/m}^2$ ($86\ \mu\text{m}$) across all sampled members.
6. **Foundation Stub Cleats:** Ensure stub length matches foundation chimney depth and that stub cleat angle thickness matches design reactions.
7. **BBS Consistency:** Check that bar diameters, cutting lengths, and lap splices match the structural foundation drawing.

---

## 3. Comment Classification Taxonomy

Review comments must be categorized objectively:
- **Status A (Approved):** Document fully complies with technical specifications. Work may proceed.
- **Status B (Approved with Comments):** Minor drafting errors or non-critical notations. Contractor may proceed with fabrication incorporating noted comments; no resubmission needed.
- **Status C (Revise and Resubmit):** Significant discrepancies, violation of IS 802 slenderness limits, unverified steel grades, or incorrect foundation reactions. Work **cannot** proceed until corrected and re-approved.
- **Status D (Rejected):** Fundamentally flawed design, violation of statutory CEA clearances, or unapproved material substitutions.
