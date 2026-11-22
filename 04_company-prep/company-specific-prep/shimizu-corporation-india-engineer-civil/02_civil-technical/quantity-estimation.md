# Technical Guide: Quantity Takeoff & Rate Analysis
## IS 1200 Measurement Methods, BOQ Extraction & Rate Derivation

[![Module](https://img.shields.io/badge/Module-Quantity%20Estimation-blue.svg)](./shimizu-corporation-india-engineer-civil/02_civil-technical/quantity-estimation.md)
[![Standards](https://img.shields.io/badge/Standards-IS%201200%20%7C%20CPWD%20DAR-orange.svg)](./shimizu-corporation-india-engineer-civil/11_resources/indian-standards.md)
[![JD Link](https://img.shields.io/badge/JD%20Responsibility-1%20%26%207-green.svg)](./shimizu-corporation-india-engineer-civil/01_company-and-role/jd-to-preparation-matrix.md)

---

## 1. Principles of Civil Measurement (IS 1200 Series)

Standard units and measurement conventions according to **IS 1200**:
- **Earthwork (Part 1):** Excavation, backfilling, and carting measured in **cubic meters (m�)** net volume. No allowance for bulking. Working space allowance: 300 mm each side for pits $>1.5$ m depth.
- **Plain & Reinforced Concrete (Part 2):** Measured in **cubic meters (m�)** without deduction for rebar volume or small openings $<0.1$ m�.
- **Formwork / Shuttering (Part 14):** Measured in **square meters (m�)** of contact area with wet concrete.
- **Reinforcement (Part 8):** Measured in **metric tons (MT)** calculated from BBS cutting lengths and standard nominal weights ($d^2/162.2$).
- **Structural Steelwork (Part 8):** Measured in **metric tons (MT)** based on standard theoretical weights.

---

## 2. Worked Numerical: Equipment Foundation Quantity Takeoff

**Project Scope:** A machine foundation pit has a base concrete raft ($8.0 \times 6.0 \times 1.2$ m depth) supporting two raised equipment pedestals (each $1.5 \times 1.5 \times 0.8$ m height).
- Blinding concrete (PCC M10): 100 mm thick, extending 100 mm beyond raft on all sides.
- Excavation: 1:1 side slopes in ordinary soil; foundation depth is 2.5 m below natural ground level (NGL).

### Quantities Calculation:
1. **PCC Dimensions:** Length = $8.0 + 2(0.1) = 8.2$ m; Width = $6.0 + 2(0.1) = 6.2$ m; Thickness = $0.1$ m.
   $$\text{PCC Volume} = 8.2 \times 6.2 \times 0.10 = \mathbf{5.084 \text{ m�}}$$
2. **Raft Concrete (RCC M35):**
   $$\text{Raft Volume} = 8.0 \times 6.0 \times 1.2 = \mathbf{57.60 \text{ m�}}$$
3. **Pedestals Concrete (2 Nos):**
   $$\text{Pedestal Volume} = 2 \times (1.5 \times 1.5 \times 0.8) = \mathbf{3.60 \text{ m�}}$$
4. **Total RCC M35 Concrete:** $57.60 + 3.60 = \mathbf{61.20 \text{ m�}}$.
5. **Formwork Contact Area:**
   - Raft perimeter = $2 \times (8.0 + 6.0) \times 1.2 = 33.60$ m�.
   - Pedestal sides = $2 \times [4 \times (1.5 \times 0.8)] = 9.60$ m�.
   - Total Formwork Area = $33.60 + 9.60 = \mathbf{43.20 \text{ m�}}$.
6. **Estimated Rebar (at standard industrial foundation density of 110 kg/m�):**
   $$\text{Steel Weight} = 61.20 \text{ m�} \times 110 \text{ kg/m�} = 6,732 \text{ kg} = \mathbf{6.732 \text{ MT}}$$

---

## 3. Rate Analysis for M25 Grade Concrete (Per 1.0 m� Executed)

Following standard CPWD Delhi Analysis of Rates (DAR) principles:

| Item / Resource | Consumption Coeff | Unit | Basic Rate (?) | Amount (?) |
|---|:---:|:---:|---:|---:|
| **Materials:** | | | | |
| OPC 53 Grade Cement | 330 | kg | 7.00 | 2,310.00 |
| Coarse Sand (Zone II) | 0.45 | m� | 1,200.00 | 540.00 |
| 20 mm Graded Aggregate | 0.55 | m� | 1,400.00 | 770.00 |
| 10 mm Graded Aggregate | 0.35 | m� | 1,450.00 | 507.50 |
| Superplasticizer Admixture | 2.5 | kg | 85.00 | 212.50 |
| Water & Curing | Lump sum | - | - | 50.00 |
| **Total Material Cost (A)** | | | | **?4,390.00** |
| **Labor & Plant:** | | | | |
| Mason (Skilled) | 0.20 | Day | 850.00 | 170.00 |
| Beldar / Helper (Unskilled) | 1.20 | Day | 550.00 | 660.00 |
| Concrete Mixer & Vibrator Hire | 1.0 | m� | 180.00 | 180.00 |
| **Total Labor & Equipment (B)** | | | | **?1,010.00** |
| **Subtotal Cost (A + B)** | | | | **?5,400.00** |
| Water & Power Charges @ 1% | | | | ?54.00 |
| Contractor's Profit & Overheads @ 15% | | | | ?818.10 |
| **Base Rate per m� (Excluding GST)** | | | | **?6,272.10** |
| GST @ 18% | | | | ?1,128.98 |
| **Final Unit Rate per m�** | | | | **?7,401.08** |
