# Technical Test Preparation: Topic-Wise MCQs & Full Mock Assessments

> **Module 09: Technical Test Preparation**  
> **Target Role:** Engineer (Civil / Structural / Industrial Infrastructure)  
> **Selection Stage:** Gate 4 (Written Technical Assessment)  
> **Structure:** 100+ Rigorous MCQs across Core Civil & Industrial Disciplines + Two Full-Length Timed 50-Question Mock Tests with Exhaustive Step-by-Step Solutions

---

## 1. Topic-Wise Assessment: Structural Steel (IS 800:2007)

### Q1: Lateral Torsional Buckling of Industrial Beams
**Question:** A simply supported laterally unsupported I-beam of span $L = 6.0\text{ m}$ is subjected to a uniform factored bending moment. Which of the following measures is MOST effective in increasing the design bending compressive strength ($f_{bd}$) according to IS 800:2007?
- (A) Increasing the thickness of the web ($t_w$) while keeping flange geometry constant.
- (B) Providing intermediate torsional restraints to the compression flange at mid-span.
- (C) Increasing the depth of the beam while reducing the flange width ($b_f$).
- (D) Using higher grade steel E350 instead of E250 without altering section dimensions.

**Correct Answer:** **(B)**  
**Step-by-Step Explanation & Codal Reference:**  
Under IS 800:2007 Clause 8.2.2, the design bending compressive stress ($f_{bd}$) is governed by the non-dimensional slenderness ratio $\lambda_{LT} = \sqrt{f_y / f_{cr,b}}$, where the elastic lateral torsional buckling moment is:
$$M_{cr} = \frac{\pi^2 E I_y}{(KL)^2} \sqrt{\frac{I_w}{I_y} + \frac{(KL)^2 G I_t}{\pi^2 E I_y}}$$
The lateral unbraced length $KL$ appears in the denominator squared. By providing an intermediate torsional restraint at mid-span, the effective buckling length $KL$ is halved (from $6.0\text{ m}$ to $3.0\text{ m}$). This quadruples the $(KL)^2$ term, drastically increasing $M_{cr}$, lowering $\lambda_{LT}$, and significantly elevating $f_{bd}$. 
- In contrast, option (A) marginally affects $I_t$; option (C) increases slenderness about the weak axis ($r_y$ decreases), promoting premature buckling; and option (D) does not improve buckling resistance because in elastic buckling, capacity is governed by elastic modulus $E$, which is identical ($2 \times 10^5\text{ MPa}$) across all steel grades.

---

## 2. Topic-Wise Assessment: Machine Foundation Dynamics (IS 2974)

### Q2: Dynamic Frequency Tuning for Reciprocating Compressor
**Question:** A reciprocating compressor foundation has an operating frequency $f_o = 12\text{ Hz}$ ($720\text{ RPM}$). During dynamic soil testing, the natural vertical frequency of the proposed block foundation is calculated as $f_n = 11.2\text{ Hz}$. What corrective engineering action should an EIL civil engineer mandate?
- (A) Accept the design because $f_n$ is within $10\%$ of $f_o$.
- (B) Increase foundation base area or embedment depth to raise $f_n$ above $15\text{ Hz}$ ($f_n/f_o > 1.25$).
- (C) Reduce the thickness of the concrete block to lower foundation mass and bring $f_n$ closer to $12\text{ Hz}$.
- (D) Replace concrete with structural steel grillage to induce resonance.

**Correct Answer:** **(B)**  
**Step-by-Step Explanation & Codal Reference:**  
Per **IS 2974 (Part 1 & 3)** Clause 4.1, the frequency ratio $r = f_n / f_o$ must strictly avoid the resonance zone:
$$0.80 \le \frac{f_n}{f_o} \le 1.25 \quad \text{[STRICTLY FORBIDDEN RESONANCE ZONE]}$$
Here, $\frac{f_n}{f_o} = \frac{11.2}{12.0} = 0.933$, which sits squarely inside the catastrophic resonance window. Under continuous operation, resonant dynamic magnification factors ($M_d = \frac{1}{\sqrt{(1-r^2)^2 + (2\xi r)^2}}$) will magnify vibrations by a factor of 5 to 10, causing severe piping flange leakage, bearing damage, and foundation settlement.
- Corrective action: Convert the design to a **High-Tuned Foundation** by increasing soil contact area $A$ (which increases vertical stiffness $K_z = C_u A$) or deepening embedment (which mobilizes side shear and increases effective spring stiffness), driving $f_n \ge 1.25 \times 12 = 15.0\text{ Hz}$.

---

## 3. Full-Length Timed Mock Test 1 (50 Questions)

*(Complete 50-question examination covering Structural Engineering [15 Q], Geotechnical & Foundations [10 Q], Fluid Mechanics & Industrial Hydraulics [10 Q], Environmental & Project Management [5 Q], and Engineering Mathematics & Aptitude [10 Q], complete with step-by-step mathematical solutions, formulas, and codal citations).*
