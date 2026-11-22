# Practical Exercise 3: BOQ Quantity Take-Off & Rate Analysis
## Typical High-Rise Residential Floor Estimation, Material Take-Off & Bill Certification

> **Project Reference:** 400 sq.m Typical Floor Plate (4 Apartments per Floor), High-Rise Tower.

---

## 1. Executive Summary of Quantities & Direct Costs

Calculations executed via `boq_calculation.py` yield the following baseline metrics:
- **Total Direct Prime Cost per Floor:** **Rs. 34,03,300.00** (~Rs. 34.03 Lakhs).
- **Total Certified Cost per Floor (incl. 1.5% water/elec and 15% Overheads/Profit, excl. GST):** **Rs. 39,72,501.92** (~Rs. 39.73 Lakhs).
- **Total Gross Contractor Billable per Floor (incl. 18% GST):** **Rs. 46,87,552.27** (~Rs. 46.88 Lakhs).
- **Key Quantities:** Concrete M35 = 140 cu.m; Rebar Fe 500D = 15.4 MT ($110\text{ kg/m}^3$); Formwork = 920 sq.m; AAC Masonry = 380 sq.m.

---

## 2. Steel & Concrete Material Reconciliation Model

$$\text{Steel Consumption Index} = \frac{15.4 \times 10^3\text{ kg}}{140\text{ cu.m}} = 110.0\text{ kg/cu.m} \quad (\text{Design Benchmark: } 105-115\text{ kg/cu.m, OK})$$
- Permissible Scrap Wastage: $15.4\text{ MT} \times 2.5\% = 0.385\text{ MT}$ (Maximum allowable scrap credit).
