# Practical Exercise 4: QA/QC Statistical Dashboard
## Concrete Cube Strength Quality Forensics, CoV Analysis & Non-Conformance Tracking

> **Dataset:** 100 Consecutive M35 Structural Concrete Pours (Columns and Shear Walls).  
> **Standards:** IS 456:2000 Clause 15.4, IS 516.

---

## 1. Statistical Results Summary (from `qaqc_analyzer.py`)

- **Total Batches Audited:** 100 pours.
- **Characteristic Strength ($f_{ck}$):** 35.0 MPa.
- **Mean Achieved Strength:** **39.84 MPa** (Well above 35 MPa).
- **Standard Deviation ($\sigma$):** **1.96 MPa** (Signifies excellent plant batching quality control; IS 456 benchmark $\le 5.0\text{ MPa}$).
- **Coefficient of Variation (CoV):** **4.91%** (Values $< 10\%$ reflect elite ready-mix batching precision).
- **Target Mean Strength ($f_{ck} + 1.65\sigma$):** **38.23 MPa** (Benchmark for mix design compliance per IS 10262).

---

## 2. Non-Conformance Identification & CAPA Case Study

- **Failure Incident:** Pour #46 produced a 28-day result of **31.5 MPa** (Below individual minimum threshold of $35 - 3 = 32.0\text{ MPa}$).
- **Corrective Action Executed:**
  1. Category A NCR #NCR-2026-T2-046 issued to RMC batching plant.
  2. In-situ non-destructive testing (UPV and Rebound Hammer) conducted across affected Floor 11 column grid.
  3. Rebound hammer confirmed surface compressive index equivalent to 34.0 MPa; UPV pulse velocity was 4.2 km/sec (Good quality).
  4. Structural Engineer reviewed column load margins and cleared the member for service without structural de-rating.
