# Scenario-Based Technical Interview Challenges

> **Scope:** Realistic engineering problem-solving scenarios evaluated in Reliance New Energy civil/structural interviews `[JD]`.

---

## Scenario 1: Tower Foundation Uplift Failure
**Problem Statement:** A 400 kV angle tower footing calculation fails the uplift stability check ($FS = 0.88 < 1.20$) due to a high water table. What practical engineering solutions do you evaluate?  
**Structured Engineering Response:**
1. **Increase Base Pad Area (First Line of Defense):** Increasing pad footprint from $2.4\text{ m} \times 2.4\text{ m}$ to $3.0\text{ m} \times 3.0\text{ m}$ expands the soil frustum base, increasing resisting soil volume quadratically ($V \propto B^2$).
2. **Increase Foundation Depth:** Deepening the excavation from $3.0\text{ m}$ to $3.8\text{ m}$ increases frustum height and top surface width ($B_{top} = B + 2 D \tan\theta$), yielding cubic volume growth.
3. **Engineered Granular Backfill with Geogrid:** If native marine clay has poor shear strength ($\theta \approx 5^\circ$), replace pit backfill with compacted well-graded crushed gravel ($\gamma \ge 20\text{ kN/m}^3, \phi \ge 38^\circ, \theta \ge 25^\circ$).
4. **Switch to Bored Cast-in-Situ Piles:** If soil is very soft and deep excavation induces pit cave-in, convert the footing to a 2-pile or 4-pile group transferring uplift through skin friction.

---

## Scenario 2: Conductor Clearance Violation at Maximum Operating Temperature
**Problem Statement:** During PLS-CADD line profiling, a mid-span conductor clearance check over a rural road shows $8.20\text{ m}$ at $85^\circ\text{C}$, failing the CEA statutory limit of $8.84\text{ m}$. How do you resolve it?  
**Structured Engineering Response:**
1. **Insert Tower Body Extension:** Add a $+3.0\text{ m}$ or $+6.0\text{ m}$ standard body extension to one or both adjacent towers to raise cross-arm elevation.
2. **Re-Spot Tower Location:** Shift one tower closer to the road crossing to reduce span length ($L$), decreasing mid-span catenary sag ($S \propto L^2$).
3. **Increase Everyday Conductor Tension:** If within safe vibration limits ($\le 22\%$ UTS), increase stringing tension to flatten the catenary.
4. **Conductor Re-Conductoring:** In critical corridors, evaluate High-Temperature Low-Sag (HTLS) conductors (e.g., ACCC) with composite carbon cores having minimal thermal expansion coefficients ($\alpha \approx 11.5 \times 10^{-6}/^\circ\text{C}$).

---

## Scenario 3: Tower Leg Member Overstressed in PLS-TOWER
**Problem Statement:** Finite element analysis in PLS-TOWER shows that the bottom panel corner leg member exhibits a stress utilization ratio of $1.14$ ($14\%$ overstress) under broken-wire loading. How do you optimize it?  
**Structured Engineering Response:**
1. **Upgrade Steel Grade:** If modeled with Grade E250 ($f_y = 250\text{ MPa}$), upgrade the bottom two panels to high-strength structural steel Grade E350 ($f_y = 350\text{ MPa}$). This increases yield capacity by $40\%$ without changing section geometry.
2. **Increase Flange Thickness:** If section is ISA $150\times 150\times 12$, up-gauge to ISA $150\times 150\times 15$ or ISA $200\times 200\times 16$.
3. **Sub-Divide Unbraced Length ($L_{eff}$):** Add secondary redundant bracing to halve unsupported length ($L/2$), reducing slenderness $\lambda$ and elevating allowable compressive stress $F_{cd}$.
4. **Audit Applied Loads:** Verify that broken-wire longitudinal loads reflect actual insulator swing slip reduction factors permitted by IS 802.

---

## Scenario 4: Low Soil Bearing Capacity in Geotechnical Report
**Problem Statement:** A borehole log at a river approach tower reveals soft alluvial clay with $N = 3$ and safe bearing capacity $SBC = 60\text{ kPa}$ down to 12 m depth. How does this affect foundation selection?  
**Structured Engineering Response:**
- An isolated pad footing would require an impractical base width ($> 5\text{ m} \times 5\text{ m}$) and would suffer excessive consolidation settlement under heavy leg compression ($P_{comp} > 800\text{ kN}$).
- **Decision:** Mandate a **Bored Cast-in-Situ Reinforced Concrete Pile Group** ($4 \times 800\text{ mm}$ dia piles per leg) penetrating soft clay into dense underlying sand/weathered rock at $15 - 18\text{ m}$ depth. Design pile group for downward compression, skin friction uplift, and lateral shear bending moments per IS 2911.

---

## Scenario 5: Vendor Drawing Discrepancy
**Problem Statement:** A fabricator submits tower shop drawings where bolt pitch spacing is detailed as $40\text{ mm}$ for M20 bolts. How do you review and report this?  
**Structured Engineering Response:**
- Under IS 802 (Part 1/Sec 2) and IS 800: Minimum bolt pitch $p \ge 2.5 \cdot d_{bolt} = 2.5 \times 20\text{ mm} = 50.0\text{ mm}$.
- Detail of $40\text{ mm}$ violates the mandatory minimum pitch, creating severe plate tear-out and bolt shear failure risk.
- **Action:** Classify drawing as **Status C (Revise and Resubmit)**. Issue formal Technical Query / Non-Conformance Report (NCR) directing fabricator to correct pitch to $\ge 50\text{ mm}$ and adjust gusset plate lengths accordingly.

---

## Scenario 6: Reconciling BOQ vs. Site Consumption Discrepancies
**Problem Statement:** At month-end reconciliation, actual concrete consumed on site for 10 tower foundations is $168\text{ m}^3$, whereas theoretical BOQ drawing volume is $140.2\text{ m}^3$ (a $19.8\%$ overrun). How do you investigate?  
**Structured Engineering Response:**
1. Check pit excavation profiles: Were foundation pits over-excavated without formwork, leading to direct pouring against irregular earth faces?
2. Audit PCC mud mat thickness: Did site team pour $200\text{ mm}$ PCC instead of drawing-specified $100\text{ mm}$ due to uneven pit excavation?
3. Review batch plant batch tickets and slump test logs to rule out unrecorded transit truck washouts.
4. Enforce contractual wastage limit ($2.5\%$): Deduct excess unauthorized concrete volume ($168 - 140.2 \times 1.025 = 24.3\text{ m}^3$) from contractor's monthly payment.

---

## Scenario 7: Unexpected Software Model Support Reactions
**Problem Statement:** Your 3D tower structural model in STAAD.Pro yields positive vertical uplift reactions at all four base support nodes under transverse wind load. What is the modeling error?  
**Structured Engineering Response:**
- Total vertical equilibrium requires $\sum F_z = 0$. If all four nodes experience upward reactions, the tower is defying gravity!
- **Probable Errors:**
  1. Gravity load direction sign error: Dead weight applied as $+Z$ or $+Y$ instead of $-Z$ or $-Y$.
  2. Missing self-weight command: Model lacks structural steel self-weight, and vertical load cases were inadvertently inverted.
  3. Load combination factor error: Applied negative multiplier to dead weight in load combination definition.
- **Action:** Perform manual statics check: calculate total dead weight ($W \approx 120 - 350\text{ kN}$), verify overturning moment equilibrium, and correct load combination syntax.

---

## Scenario 8: Tower Location with Difficult Marsh Access & Weak Soil
**Problem Statement:** A 765 kV tower location falls in a tidal salt marsh in the Gulf of Kutch with zero road access and highly corrosive saline mud. What design and construction adjustments are required?  
**Structured Engineering Response:**
1. **Foundation Typology:** Cast-in-situ bored piles installed using amphibious crawler rigs or temporary timber corduroy access roads.
2. **Durability & Corrosion Protection:**
   - Concrete: Grade M40 with Sulfate Resistant Portland Cement (SRPC) + micro-silica; clear cover $= 75\text{ mm}$.
   - Sacrificial steel pile casing left in ground through the tidal zone.
   - Hot-dip galvanization on tower steel increased to $120\ \mu\text{m}$ ($850\text{ g/m}^2$) with secondary epoxy coal-tar coating on bottom $3\text{ m}$ above ground.
3. **Structural Clearance:** Add $+6.0\text{ m}$ body extension to maintain conductor clearance above high astronomical tide (HAT) and storm surge levels.
