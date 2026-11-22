# Mock Test 03: Integrated Design, Foundations & BOQ

> **Time Allowed:** 90 Minutes | **Total Marks:** 75 Marks | **Negative Marking:** -0.50 for MCQs  
> **Syllabus:** Full-Scope Transmission Engineering, Foundation Stability, BBS, Software & Codes `[PRACTICE]`.

---

## Section A: Multiple Choice Questions (2 Marks Each — 30 Marks)

1. The primary purpose of stub cleats attached to a transmission tower stub angle inside a foundation chimney is to:  
   (A) Prevent electric shock  
   (B) Provide mechanical bearing against chimney concrete to transfer axial uplift/compression  
   (C) Serve as aesthetic trim  
   (D) Act as seismic dampers  

2. In PLS-CADD, "Method 4" structure modeling refers to:  
   (A) Modeling structures as simple allowable span sticks  
   (B) Applying full finite element lattice tower models (.tow) with non-linear member checks  
   (C) Hand drafting profiles in AutoCAD  
   (D) Estimating project BOQ costs  

3. The weight of reinforcement steel per meter for a $16\text{ mm}$ diameter bar is:  
   (A) $0.888\text{ kg/m}$  
   (B) $1.208\text{ kg/m}$  
   (C) $1.578\text{ kg/m}$  
   (D) $2.466\text{ kg/m}$  

4. In STAAD.Pro default global coordinates for a space frame model, the vertical elevation axis is:  
   (A) Global X-axis  
   (B) Global Y-axis  
   (C) Global Z-axis  
   (D) Local minor axis  

5. In IS 4091 inverted frustum calculation for pad footings, the frustum angle $\theta$ in submerged soil is typically reduced to:  
   (A) $0^\circ$  
   (B) $10^\circ - 15^\circ$  
   (C) $20^\circ - 30^\circ$  
   (D) $45^\circ$  

6. What is the standard deduction for a single $90^\circ$ bend when preparing a Bar Bending Schedule (BBS) per IS 2502?  
   (A) $1 \times d$  
   (B) $2 \times d$  
   (C) $3 \times d$  
   (D) $4 \times d$  

7. Under IS 802 (Part 1/Sec 2), the maximum allowable slenderness ratio $\lambda$ for redundant members in a tower is:  
   (A) 120  
   (B) 180  
   (C) 200  
   (D) 250  

8. For a $765\text{ kV}$ line, CEA regulations mandate that the minimum phase-to-earth electrical air gap under maximum conductor swing must be:  
   (A) $1.50\text{ m}$  
   (B) $3.05\text{ m}$  
   (C) $4.90\text{ m}$  
   (D) $6.50\text{ m}$  

9. What is the primary cause of torsional moment on a transmission tower body?  
   (A) Symmetrical dead load of conductors  
   (B) Wind blowing parallel to the line  
   (C) Unbalanced longitudinal pull from a broken phase conductor acting at a cross-arm tip  
   (D) Balanced stringing tension  

10. In a geotechnical investigation report, the dilatancy correction for SPT N-value is applied when:  
    (A) Soil is dry coarse gravel  
    (B) Soil is saturated fine sand/silt and measured $N > 15$  
    (C) Soil is over-consolidated clay  
    (D) Water table is deeper than $20\text{ m}$  

11. What is the allowable factor of safety for pad foundation uplift under broken wire loading according to IS 4091?  
    (A) 1.00  
    (B) 1.20  
    (C) 1.50  
    (D) 2.00  

12. In a transmission tower BOQ, PCC (M10) under the foundation pad is measured under:  
    (A) Running meter  
    (B) Square meter of surface  
    (C) Cubic meter ($m^3$)  
    (D) Lump sum  

13. Which software package is specifically dedicated to detailed non-linear finite element lattice tower member design?  
    (A) PLS-CADD  
    (B) PLS-TOWER  
    (C) AutoCAD Civil 3D  
    (D) ArcGIS  

14. For structural steel angles conforming to IS 2062 Grade E250, the minimum yield strength $f_y$ is:  
    (A) $200\text{ MPa}$  
    (B) $250\text{ MPa}$  
    (C) $350\text{ MPa}$  
    (D) $410\text{ MPa}$  

15. In vendor technical document reviews, a drawing marked with minor non-conformances that do not compromise structural safety should be classified as:  
    (A) Accepted  
    (B) Accepted with Comments  
    (C) Revise and Resubmit  
    (D) Rejected  

---

## Section B: Integrated Numerical Design Problems (15 Marks Each — 45 Marks)

### Problem 16 (15 Marks) — Tower Base Reactions & Overturning Equilibrium
A $400\text{ kV}$ double-circuit tangent lattice tower has:
- Base footing footprint: $B \times B = 8.0\text{ m} \times 8.0\text{ m}$ (square base).
- Total vertical dead load of tower steel + conductors + insulators: $W_{total} = 320.0\text{ kN}$.
- Transverse wind forces:
  - $F_{w1} = 60.0\text{ kN}$ at top cross-arm elevation $Z_1 = 40.0\text{ m}$.
  - $F_{w2} = 50.0\text{ kN}$ at middle cross-arm elevation $Z_2 = 32.0\text{ m}$.
  - $F_{w3} = 50.0\text{ kN}$ at bottom cross-arm elevation $Z_3 = 24.0\text{ m}$.
  - $F_{wb} = 40.0\text{ kN}$ on tower body centroid elevation $Z_b = 18.0\text{ m}$.
1. Calculate the total overturning moment at foundation base level ($M_{OT}$). (5 Marks)
2. Determine the leg push-pull couple ($F_{couple}$). (4 Marks)
3. Calculate maximum downward compression on leeward legs and net uplift on windward legs. (6 Marks)

### Problem 17 (15 Marks) — Pad & Chimney Inverted Frustum Uplift Check
Using the net uplift from Problem 16 ($P_{uplift} = 227.5\text{ kN}$), check the uplift stability of a proposed pad & chimney footing:
- Depth $D = 3.0\text{ m}$.
- Pad Footing: $B_0 \times B_0 = 2.2\text{ m} \times 2.2\text{ m}$, pad thickness $t_p = 0.50\text{ m}$.
- Chimney: $0.50\text{ m} \times 0.50\text{ m}$, height $h_c = 2.50\text{ m}$.
- Concrete density $\gamma_c = 24.0\text{ kN/m}^3$.
- Soil density $\gamma = 18.0\text{ kN/m}^3$. Frustum angle $\theta = 20^\circ$ ($\tan 20^\circ = 0.3640$). Groundwater table is deep ($> 5\text{ m}$).
1. Calculate total concrete volume and concrete weight. (4 Marks)
2. Calculate total soil frustum volume and net soil weight. (6 Marks)
3. Determine total uplift resistance ($U_{total}$) and Factor of Safety ($FS_{uplift}$). Evaluate compliance against IS 4091 ($FS \ge 1.50$ for normal wind). (5 Marks)

### Problem 18 (15 Marks) — Foundation Reinforcement & Bar Bending Schedule
For the pad footing in Problem 17 ($B_0 = 2,200\text{ mm}$, $t_p = 500\text{ mm}$, clear cover $= 50\text{ mm}$):
- Pad Bottom Mesh: $12\text{ mm}$ dia bars @ $150\text{ mm}$ c/c in both directions with $150\text{ mm}$ vertical end U-bends.
- Chimney ($500\text{ mm} \times 500\text{ mm}$, height $2,500\text{ mm}$, clear cover $= 75\text{ mm}$):
  - 8 Nos $16\text{ mm}$ dia vertical main bars with $300\text{ mm}$ L-bends into the footing base.
1. Calculate the cutting length of one $12\text{ mm}$ pad mesh bar (including $90^\circ$ bend deductions). (5 Marks)
2. Calculate the cutting length of one $16\text{ mm}$ chimney vertical bar. (4 Marks)
3. Calculate the total steel reinforcement weight for one complete foundation leg (including pad mesh and chimney verticals). (6 Marks)

---

## Complete Solutions & Answer Key

### Section A Answers:
1. **(B) Provide mechanical bearing** — Smooth galvanized steel stubs require cleats to transfer tension/compression into concrete.
2. **(B) Full finite element tower models (.tow)** — Highest accuracy level in PLS-CADD.
3. **(C) $1.578\text{ kg/m}$** — $16^2 / 162 = 256 / 162 = 1.578\text{ kg/m}$.
4. **(B) Global Y-axis** — Standard STAAD.Pro convention (Y is vertical elevation).
5. **(B) $10^\circ - 15^\circ$** — Submerged soils exhibit reduced shear failure spread.
6. **(B) $2 \times d$** — IS 2502 standard deduction for $90^\circ$ bend.
7. **(D) 250** — IS 802 (Part 1/Sec 2) Clause 6.1 for redundant members.
8. **(C) $4.90\text{ m}$** — CEA regulations for 765 kV phase-to-earth clearance.
9. **(C) Unbalanced longitudinal pull** — Broken wire induces massive torsion $T \times L_{arm}$.
10. **(B) Saturated fine sand/silt and $N > 15$** — Dilatancy correction per IS 2131.
11. **(B) 1.20** — IS 4091 Factor of Safety under broken wire loading.
12. **(C) Cubic meter ($m^3$)** — Standard measurement unit for concrete per IS 1200.
13. **(B) PLS-TOWER** — Purpose-built 3D lattice tower analysis and member optimization.
14. **(B) $250\text{ MPa}$** — Minimum yield strength for Grade E250 structural steel.
15. **(B) Accepted with Comments** — Standard engineering document review classification.

### Section B Solutions:

#### Solution to Problem 16:
1. Overturning Moment:
   $$M_{OT} = (60 \times 40) + (50 \times 32) + (50 \times 24) + (40 \times 18) = 2,400 + 1,600 + 1,200 + 720 = 5,920\text{ kN}\cdot\text{m}$$
2. Leg Push-Pull Couple:
   $$F_{couple} = \frac{M_{OT}}{2 \cdot B} = \frac{5,920}{2 \times 8.0} = \frac{5,920}{16.0} = 370.0\text{ kN}$$
3. Dead Load per Leg:
   $$P_{dead} = \frac{W_{total}}{4} = \frac{320.0}{4} = 80.0\text{ kN} \quad (\text{downward})$$
   - Leeward Leg Compression:
     $$P_{comp} = P_{dead} + F_{couple} = 80.0 + 370.0 = 450.0\text{ kN} \quad (\text{Compression})$$
   - Windward Leg Net Uplift:
     $$P_{uplift} = -P_{dead} + F_{couple} = -80.0 + 370.0 = +290.0\text{ kN} \quad (\text{Net Uplift})$$

#### Solution to Problem 17:
1. Concrete Volume & Weight:
   - Pad: $V_p = 2.2 \times 2.2 \times 0.50 = 2.420\text{ m}^3$.
   - Chimney: $V_c = 0.50 \times 0.50 \times 2.50 = 0.625\text{ m}^3$.
   - Total $V_{conc} = 3.045\text{ m}^3$.
   - Concrete Weight: $W_{conc} = 3.045 \times 24.0 = 73.08\text{ kN}$.
2. Soil Frustum Volume & Weight:
   - Base width: $B_0 = 2.20\text{ m}$.
   - Depth $D = 3.0\text{ m}$, $\tan 20^\circ = 0.3640$.
   - Top width: $B_{top} = 2.20 + 2(3.0)(0.3640) = 2.20 + 2.184 = 4.384\text{ m}$.
   - Total Frustum Volume:
     $$V_{tot} = \frac{3.0}{3} [(2.2)^2 + (4.384)^2 + (2.2 \times 4.384)] = 1.0 [4.840 + 19.220 + 9.645] = 33.705\text{ m}^3$$
   - Net Soil Volume: $V_s = 33.705 - 3.045 = 30.660\text{ m}^3$.
   - Soil Weight: $W_s = 30.660 \times 18.0 = 551.88\text{ kN}$.
3. Total Uplift Resistance & Factor of Safety:
   $$U_{total} = W_{conc} + W_s = 73.08 + 551.88 = 624.96\text{ kN}$$
   - Applied Uplift: $P_{uplift} = 290.0\text{ kN}$.
   - Factor of Safety:
     $$FS = \frac{624.96}{290.00} = 2.155 \approx 2.16$$
   - Compliance check: $FS = 2.16 \ge 1.50$ **[PASSED WITH 44% RESERVE MARGIN]**.

#### Solution to Problem 18:
1. Cutting Length of Pad Mesh Bar ($12\text{ mm}$ dia):
   - Horizontal length $= 2,200 - 2(50\text{ cover}) = 2,100\text{ mm}$.
   - Two vertical U-bends of $150\text{ mm}$ each: $+ 2(150) = + 300\text{ mm}$.
   - Two $90^\circ$ bend deductions: $- 2(2 \times d) = - 2(2 \times 12) = - 48\text{ mm}$.
   - Cutting Length: $L_c = 2,100 + 300 - 48 = 2,352\text{ mm} = 2.352\text{ m}$.
2. Cutting Length of Chimney Vertical Bar ($16\text{ mm}$ dia):
   - Chimney height $+ 400\text{ mm}$ embedment into pad $- 75\text{ mm}$ top cover $= 2,500 + 400 - 75 = 2,825\text{ mm}$.
   - One $90^\circ$ L-bend into footing base $= + 300\text{ mm}$.
   - One $90^\circ$ bend deduction: $- (2 \times d) = - (2 \times 16) = - 32\text{ mm}$.
   - Cutting Length: $L_c = 2,825 + 300 - 32 = 3,093\text{ mm} = 3.093\text{ m}$.
3. Reinforcement Weight Calculation:
   - Number of pad bars: $\frac{2,100}{150} + 1 = 15$ bars per layer. For 2 orthogonal layers: $30$ bars.
   - Total length of $12\text{ mm}$ pad bars: $30 \times 2.352\text{ m} = 70.56\text{ m}$.
   - Weight of $12\text{ mm}$ steel: $70.56 \times 0.888\text{ kg/m} = 62.66\text{ kg}$.
   - Chimney verticals ($16\text{ mm}$): 8 bars $\times 3.093\text{ m} = 24.74\text{ m}$.
   - Weight of $16\text{ mm}$ steel: $24.74 \times 1.578\text{ kg/m} = 39.04\text{ kg}$.
   - Chimney ties ($8\text{ mm}$, 18 nos, cutting length $1.46\text{ m}$): $18 \times 1.46 = 26.28\text{ m} \implies 26.28 \times 0.395 = 10.38\text{ kg}$.
   - Total Steel Weight for One Leg:
     $$W_{steel} = 62.66 + 39.04 + 10.38 = 112.08\text{ kg}$$
