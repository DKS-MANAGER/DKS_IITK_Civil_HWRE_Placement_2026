# Technical Assessment Question Bank: Quality Assurance & Quality Control Governance
> **Primary Standards:** IS 456 / IS 516 / IS 10262 / ISO 9001

Total Questions: 35
---

### Q1. What is the primary conceptual difference between Quality Assurance (QA) and Quality Control (QC) on a construction project?
- [ ] QA is checking the finished product; QC is designing drawings
- [ ] QA is process-oriented focusing on defect prevention through systematic systems and audits; QC is product-oriented focusing on defect detection through physical inspection and testing
- [ ] QA is performed only by the client; QC is performed only by laborers
- [ ] There is no operational difference

**Correct Answer:** `QA is process-oriented focusing on defect prevention through systematic systems and audits; QC is product-oriented focusing on defect detection through physical inspection and testing`
**Difficulty:** Easy
**Standard Reference:** ISO 9001:2015 / Quality Management Principles
**Units & Assumptions:** Quality Management Systems (QMS) framework.
**Technical Explanation:** QA defines the standard operating procedures, method statements, and ITPs to prevent mistakes before they happen. QC inspects, tests, and measures physical elements (slump tests, cube crushing, rebar checks) to verify compliance.
**Common Mistakes:** Using QA and QC interchangeably; testing concrete cubes is QC, while auditing the batching plant calibration system is QA.
**Practical Site Relevance:** Direct role requirement: Assistant Manager enforces QA processes with the PMC and oversees QC testing results.
---

### Q2. What is an 'Inspection and Test Plan' (ITP) in construction quality governance?
- [ ] A list of laboratory equipment prices
- [ ] A master matrix defining all quality control activities, inspection stages, test frequencies, acceptance criteria, required records, and stakeholder responsibility hold points
- [ ] A schedule for concrete truck arrival
- [ ] An architect's design brief

**Correct Answer:** `A master matrix defining all quality control activities, inspection stages, test frequencies, acceptance criteria, required records, and stakeholder responsibility hold points`
**Difficulty:** Moderate
**Standard Reference:** ISO 9001 Quality Planning / Developer QA Systems
**Units & Assumptions:** Comprehensive inspection matrix per work package.
**Technical Explanation:** The ITP outlines every sequential verification step for a work package (e.g. Raft Foundation, Monolithic Slab, Waterproofing), identifying exactly who inspects, what standard governs, and what document is signed.
**Common Mistakes:** Treating the ITP as an optional document rather than the binding quality contract governing site execution.
**Practical Site Relevance:** The Assistant Manager audits contractor compliance against approved ITP hold points daily.
---

### Q3. In an ITP, what does a designated 'Hold Point' (H) mandate?
- [ ] Work can continue while the consultant reviews photos later
- [ ] Work must physically stop; work cannot proceed to the next stage until the designated authority conducts an inspection and formally signs off the approval record
- [ ] Workers can take a lunch break
- [ ] Contractor payments are held indefinitely

**Correct Answer:** `Work must physically stop; work cannot proceed to the next stage until the designated authority conducts an inspection and formally signs off the approval record`
**Difficulty:** Easy
**Standard Reference:** Quality Assurance Terminology / ISO 10005
**Units & Assumptions:** Mandatory quality gate.
**Technical Explanation:** A Hold Point requires formal written release before successor work can begin. For example, pre-pour rebar inspection is a mandatory Hold Point: no concrete can be poured until the pour card is signed.
**Common Mistakes:** Allowing contractors to pour concrete past a hold point based on verbal promises that 'rebar is fine'.
**Practical Site Relevance:** Absolute authority and duty of the Assistant Manager Civil Execution.
---

### Q4. What is a 'Witness Point' (W) in an Inspection and Test Plan?
- [ ] A point where work must stop for 48 hours
- [ ] An inspection point where the client/PMC is notified in advance to observe the test; if the representative is not present at the notified time, work may proceed
- [ ] A police interview after a site accident
- [ ] An arbitration hearing with the contractor

**Correct Answer:** `An inspection point where the client/PMC is notified in advance to observe the test; if the representative is not present at the notified time, work may proceed`
**Difficulty:** Moderate
**Standard Reference:** Quality Management Protocols
**Units & Assumptions:** Notification stage with advance notice period (typically 24 hours).
**Technical Explanation:** Unlike a Hold Point, a Witness Point does not obligate the contractor to stop work if the inspector fails to attend after proper contractual notice has been served.
**Common Mistakes:** Confusing Witness Points with Hold Points, causing unnecessary contractor delay claims.
**Practical Site Relevance:** Used for routine intermediate tests such as aggregate sieve analysis or moisture content checks.
---

### Q5. Under IS 456:2000 Clause 15.2.2, what is the mandatory sampling frequency for concrete cube testing on a pour of 45 cu.m?
- [ ] 1 sample (3 cubes)
- [ ] 2 samples (6 cubes)
- [ ] 3 samples (9 cubes)
- [ ] 4 samples (12 cubes)

**Correct Answer:** `4 samples (12 cubes)`
**Difficulty:** Moderate
**Standard Reference:** IS 456:2000 Table 11
**Units & Assumptions:** Cube samples; each sample consists of 3 test specimens crushed at 28 days (plus additional for 7 days).
**Technical Explanation:** IS 456 Table 11 mandates: 1-5 m3: 1 sample; 6-15 m3: 2 samples; 16-30 m3: 3 samples; 31-50 m3: 4 samples. For a 45 m3 pour, exactly 4 samples are required.
**Common Mistakes:** Casting only 1 sample for a 45 m3 floor slab, violating statutory compliance.
**Practical Site Relevance:** Core QC check: the Assistant Manager verifies cube casting frequency on every pour card.
---

### Q6. Under IS 456:2000 Clause 15.2.2, what is the concrete cube sampling requirement for a large continuous raft pour of 320 cu.m?
- [ ] 4 samples
- [ ] 8 samples
- [ ] 10 samples (4 for first 50 m3 + 1 for each additional 50 m3 or part thereof)
- [ ] 15 samples

**Correct Answer:** `10 samples (4 for first 50 m3 + 1 for each additional 50 m3 or part thereof)`
**Difficulty:** Hard
**Standard Reference:** IS 456:2000 Table 11
**Units & Assumptions:** Quantity = 320 cu.m; Samples = 4 + ceil((320 - 50) / 50) = 4 + 6 = 10 samples.
**Technical Explanation:** For pours > 50 m3: 4 samples for first 50 m3 plus 1 additional sample for each additional 50 m3 or part thereof. Excess = 320 - 50 = 270 m3 -> 270 / 50 = 5.4 -> 6 additional samples. Total = 4 + 6 = 10 samples.
**Common Mistakes:** Failing to round up fractional 50 m3 increments, or casting only 4 samples for hundreds of cubic meters.
**Practical Site Relevance:** Mandatory calculation for mass raft foundation pours and transfer girder casting.
---

### Q7. Under IS 456:2000 Clause 15.4 (amended), what is Acceptance Criterion 1 for compressive strength of concrete of grade M15 or above?
- [ ] Every cube must exceed 1.5 * fck
- [ ] The mean strength of any group of 4 consecutive non-overlapping test samples shall be >= fck + 0.825 * standard deviation (or fck + 3 N/mm2, whichever is greater)
- [ ] The average of all cubes over 1 year must exceed fck
- [ ] Every individual cube must exceed fck

**Correct Answer:** `The mean strength of any group of 4 consecutive non-overlapping test samples shall be >= fck + 0.825 * standard deviation (or fck + 3 N/mm2, whichever is greater)`
**Difficulty:** Hard
**Standard Reference:** IS 456:2000 Clause 15.4 Table 11A
**Units & Assumptions:** Compressive strength in N/mm2 (MPa) at 28 days.
**Technical Explanation:** IS 456 cl 15.4 requires statistical evaluation over groups of 4 consecutive test results. The group average must equal or exceed max(fck + 0.825*sigma, fck + 3 N/mm2).
**Common Mistakes:** Evaluating each sample in isolation without checking moving 4-consecutive statistical compliance.
**Practical Site Relevance:** Direct mathematical logic embedded in the Practical Exercise 4 QA/QC Analyzer.
---

### Q8. Under IS 456:2000 Clause 15.4, what is the mandatory acceptance threshold for any individual test result sample?
- [ ] Sample strength must be >= fck - 10 N/mm2
- [ ] Sample strength must be >= fck - 3 N/mm2
- [ ] Sample strength must equal exactly fck
- [ ] Sample strength can be any positive value if the average passes

**Correct Answer:** `Sample strength must be >= fck - 3 N/mm2`
**Difficulty:** Moderate
**Standard Reference:** IS 456:2000 Clause 15.4 Table 11A
**Units & Assumptions:** Compressive strength in N/mm2.
**Technical Explanation:** Even if the 4-consecutive mean passes, no individual sample result may fall below fck - 3 N/mm2. For M35 concrete, any single sample result below 32.0 N/mm2 represents an automatic statistical rejection.
**Common Mistakes:** Accepting a pour with 30.0 MPa in M35 because the batch plant's weekly average was 40.0 MPa.
**Practical Site Relevance:** Triggers immediate issuance of Category A Non-Conformance Report (NCR) and non-destructive investigation.
---

### Q9. What is a 'Category A' Non-Conformance Report (NCR) on a high-rise construction site?
- [ ] A cosmetic scratch on an apartment entrance door
- [ ] A major defect affecting the structural integrity, safety, load-bearing capacity, or stability of the building
- [ ] A delayed stationery delivery to the site office
- [ ] A minor painting blemish on a basement wall

**Correct Answer:** `A major defect affecting the structural integrity, safety, load-bearing capacity, or stability of the building`
**Difficulty:** Easy
**Standard Reference:** Developer QA Governance / Quality Manual
**Units & Assumptions:** NCR Classification: Category A (Structural), Category B (Serviceability), Category C (Cosmetic).
**Technical Explanation:** Category A NCRs involve critical structural risks (e.g. failed 28-day cube strengths, severe column core honeycombing, omitted shear rebar, basement wall shearing). They require formal Structural Consultant sign-off for closure.
**Common Mistakes:** Downgrading a structural column honeycombing issue to Category C to avoid reporting it to senior management.
**Practical Site Relevance:** Zero-excuse 100/0 governance: the Assistant Manager escalates Category A NCRs immediately to the Project Manager.
---

### Q10. What is the correct investigation sequence when 28-day concrete cube results fall below the IS 456 acceptance threshold?
- [ ] Demolish the building immediately without testing
- [ ] Audit batching records & testing machine -> Non-destructive testing (UPV + Rebound Hammer) -> Core cutting and crushing per IS 516 -> Structural review by Engineer-in-Charge
- [ ] Cover the concrete with plaster and proceed with the next floor
- [ ] Add cement slurry to the column surface

**Correct Answer:** `Audit batching records & testing machine -> Non-destructive testing (UPV + Rebound Hammer) -> Core cutting and crushing per IS 516 -> Structural review by Engineer-in-Charge`
**Difficulty:** Moderate
**Standard Reference:** IS 456 Clause 17 / SP 23
**Units & Assumptions:** Progressive forensic investigation protocol.
**Technical Explanation:** Step 1: Check lab records, cube density, and compression machine calibration. Step 2: In-situ NDT (UPV and Rebound Hammer). Step 3: Extract cores if NDT is doubtful. Step 4: Structural design review to determine load margins before considering strengthening or demolition.
**Common Mistakes:** Jumping directly to destructive demolition or ignoring the failure entirely.
**Practical Site Relevance:** Standard scenario question in Godrej technical interviews.
---

### Q11. What does a concrete Ultrasonic Pulse Velocity (UPV) value exceeding 4.5 km/s indicate per IS 516 Part 5 Section 1?
- [ ] Poor quality concrete with internal voids
- [ ] Excellent quality, dense concrete with minimal internal voids or microcracking
- [ ] Doubtful concrete requiring immediate repair
- [ ] High water-cement ratio

**Correct Answer:** `Excellent quality, dense concrete with minimal internal voids or microcracking`
**Difficulty:** Moderate
**Standard Reference:** IS 516 (Part 5 / Sec 1) Table 2
**Units & Assumptions:** Pulse velocity in km/second; > 4.5: Excellent; 3.5 to 4.5: Good; 3.0 to 3.5: Medium; < 3.0: Doubtful.
**Technical Explanation:** UPV measures the transit time of ultrasonic sound pulses through concrete. High velocity (> 4.5 km/s) indicates solid, well-compacted, dense concrete paste. Velocities below 3.0 km/s reveal voids, honeycombing, or cracks.
**Common Mistakes:** Conducting UPV on honeycombed surface without smoothing coupling paste, generating falsely low readings.
**Practical Site Relevance:** Non-destructive forensic tool for resolving cube failure disputes.
---

### Q12. What is the primary operational purpose of a 'Pour Card' on a high-rise construction site?
- [ ] An invoice for payment to the RMC supplier
- [ ] A mandatory multi-disciplinary quality sign-off document verifying rebar, formwork, MEP conduits, and cleanliness before concreting is authorized
- [ ] A worker overtime card
- [ ] A permit for truck parking

**Correct Answer:** `A mandatory multi-disciplinary quality sign-off document verifying rebar, formwork, MEP conduits, and cleanliness before concreting is authorized`
**Difficulty:** Easy
**Standard Reference:** Site Execution Quality Protocols
**Units & Assumptions:** 3-tier sign-off dossier per pour element.
**Technical Explanation:** A Pour Card ensures all trade disciplines (Civil Shuttering, Civil Rebar, Electrical Conduits, Plumbing Sleeves, Safety Barricades) are formally inspected and approved before the concrete pump discharges.
**Common Mistakes:** Signing pour cards retrospectively after concrete has already been poured.
**Practical Site Relevance:** Non-negotiable governance: pouring without an authorized signed pour card is a critical breach of Godrej brand standards.
---

### Q13. What is the maximum permissible variation in line, level, and plumb for vertical RCC columns and shear walls over a 3-meter lift?
- [ ] +/- 25 mm
- [ ] +/- 3 mm to 5 mm
- [ ] +/- 50 mm
- [ ] Plumb variation is not measured

**Correct Answer:** `+/- 3 mm to 5 mm`
**Difficulty:** Moderate
**Standard Reference:** IS 456 Clause 20 / SP 34
**Units & Assumptions:** Tolerance in mm measured via optical plummet, laser plumb, or total station.
**Technical Explanation:** IS 456 specifies that columns and walls should not deviate from plumb by more than 0.2% of height or 3-5mm over a 3-meter lift, and not more than 20mm over the total building height, to prevent eccentric structural moments.
**Common Mistakes:** Accepting 15mm vertical tilt on lower columns, which causes progressive eccentricity and facade cladding misalignment on upper floors.
**Practical Site Relevance:** Routine pre-pour and post-pour inspection with laser levels and plumb bobs.
---

### Q14. Under Indian Standard IS 10262, what is the 'Target Mean Compressive Strength' (f_m) formula for concrete mix design?
- [ ] f_m = f_ck
- [ ] f_m = f_ck + 1.65 * standard deviation (sigma)
- [ ] f_m = 1.15 * f_ck
- [ ] f_m = f_ck + 2.0 * sigma

**Correct Answer:** `f_m = f_ck + 1.65 * standard deviation (sigma)`
**Difficulty:** Easy
**Standard Reference:** IS 10262:2019 Clause 4.2
**Units & Assumptions:** Strength in N/mm2 (MPa); 1.65 represents the 5% statistical defect factor (z-score).
**Technical Explanation:** Concrete characteristic strength f_ck is defined as that strength below which not more than 5% of test results are expected to fall. For a normal distribution, the 5% tail corresponds to a z-score of 1.65: f_m = f_ck + 1.65 * sigma.
**Common Mistakes:** Designing concrete trial mixes to meet exactly f_ck rather than the target mean strength f_m.
**Practical Site Relevance:** Used for evaluating laboratory mix design reports submitted by RMC batching plants.
---

### Q15. What is the standard duration required for the continuous water 'Ponding Test' on bathroom and balcony waterproofing before tile laying?
- [ ] 12 hours
- [ ] 24 hours
- [ ] Minimum 72 hours (3 days) with continuous water depth of 50mm
- [ ] 10 days

**Correct Answer:** `Minimum 72 hours (3 days) with continuous water depth of 50mm`
**Difficulty:** Easy
**Standard Reference:** CPWD Waterproofing Specifications / Developer Quality Standards
**Units & Assumptions:** Continuous water ponding duration: 72 hours; water depth: minimum 50mm.
**Technical Explanation:** A 72-hour ponding test ensures water penetrates capillary pores and tests pipe sleeve penetrations. Any dampness or seepage on the soffit of the slab below represents an immediate test failure.
**Common Mistakes:** Conducting ponding for only 12-24 hours; slow capillary seepage through microcracks often takes 48 hours to appear on the underside.
**Practical Site Relevance:** Quality Hold Point: no bathroom screed or tile flooring is authorized until the 72-hour ponding clearance certificate is signed.
---

### Q16. What is the standard duration required for the water tightness testing of overhead or underground RCC water tanks under IS 3370?
- [ ] 24 hours
- [ ] 48 hours
- [ ] Minimum 7 days continuous filling
- [ ] 30 days

**Correct Answer:** `Minimum 7 days continuous filling`
**Difficulty:** Moderate
**Standard Reference:** IS 3370 (Part 1) Clause 10
**Units & Assumptions:** Water ponding duration in days; maximum allowable drop in water level = 10mm over 7 days after initial 24-hr saturation absorption.
**Technical Explanation:** RCC water tanks must be filled to top water level and allowed to stabilize for 24 hours to accommodate concrete absorption. Water level is then monitored continuously for 7 days without measurable external dampness or leakage.
**Common Mistakes:** Testing tank for 24 hours only, misinterpreting initial water absorption as a leakage failure.
**Practical Site Relevance:** Critical pre-commissioning test before handover of residential water storage infrastructure.
---

### Q17. What is the primary cause of 'hollow sound' detected during acoustic tapping inspection of vitrified floor tiles?
- [ ] Over-curing of tile surface
- [ ] Debonding between tile back and mortar/adhesive bedding bed caused by poor coverage, dry mortar, or air voids
- [ ] Tile material being porous
- [ ] High structural deflection of slab

**Correct Answer:** `Debonding between tile back and mortar/adhesive bedding bed caused by poor coverage, dry mortar, or air voids`
**Difficulty:** Easy
**Standard Reference:** IS 13712 / Ceramic Tile Installation Standards
**Units & Assumptions:** Percentage hollow tiles per room plate (Godrej tolerance: 0% in main areas).
**Technical Explanation:** Acoustic tap testing with a wooden mallet or hollow-sound inspection rod identifies areas where tile adhesive failed to achieve 100% contact bed, leaving hollow voids prone to cracking under point loads.
**Common Mistakes:** Leaving hollow tiles in place, which inevitably crack when furniture or occupant traffic is introduced.
**Practical Site Relevance:** Pre-handover snagging audit item conducted before apartment possession.
---

### Q18. What is the maximum permissible silt and clay content in fine aggregate (sand) for concrete under IS 383:2016?
- [ ] 1.0%
- [ ] 3.0% for natural sand by weight (and up to 15% for crushed rock stone dust passing 75 microns)
- [ ] 10.0% for all sand
- [ ] 20.0%

**Correct Answer:** `3.0% for natural sand by weight (and up to 15% for crushed rock stone dust passing 75 microns)`
**Difficulty:** Moderate
**Standard Reference:** IS 383:2016 Table 2 / IS 2386 Part 2
**Units & Assumptions:** Percentage by weight or volume.
**Technical Explanation:** Excess silt (> 3% in natural sand) coats aggregate particles, breaking the cement-aggregate bond and increasing water demand by up to 20%, leading to high shrinkage cracking and low compressive strength.
**Common Mistakes:** Failing to conduct jar volumetric silt testing on daily truck deliveries at the site batching yard.
**Practical Site Relevance:** Gatekeeper material quality check: incoming sand trucks with > 3% silt are rejected at the gate.
---

### Q19. What is the '5-Whys' methodology used for in construction Quality Assurance?
- [ ] An interview questionnaire for new masons
- [ ] A root-cause analysis technique that iterates 'Why did this occur?' five consecutive times to drill down past superficial symptoms to the root systemic cause
- [ ] A 5-point grading scale for concrete cubes
- [ ] A 5-day delay recovery protocol

**Correct Answer:** `A root-cause analysis technique that iterates 'Why did this occur?' five consecutive times to drill down past superficial symptoms to the root systemic cause`
**Difficulty:** Easy
**Standard Reference:** Lean Quality Management / Root Cause Analysis (RCA)
**Units & Assumptions:** Iterative problem-solving process.
**Technical Explanation:** Rather than blaming a laborer (e.g. honeycombing happened because vibrator was late), 5-Whys identifies that the backup vibrator was broken, spare parts were never ordered, and maintenance schedules were missing.
**Common Mistakes:** Stopping at the first 'why' and treating the symptom (re-patching the hole) without fixing the underlying system.
**Practical Site Relevance:** Mandatory RCA framework for closing Category A and B Non-Conformance Reports.
---

### Q20. Under IS 456, what is the maximum permissible free water-cement ratio for reinforced concrete in 'Severe' exposure condition?
- [ ] 0.55
- [ ] 0.50
- [ ] 0.45
- [ ] 0.40

**Correct Answer:** `0.45`
**Difficulty:** Moderate
**Standard Reference:** IS 456:2000 Table 5
**Units & Assumptions:** Dimensionless mass ratio; minimum cement content = 320 kg/cu.m; minimum grade = M30.
**Technical Explanation:** Severe exposure (coastal environments, heavy rain, alternate wetting/drying) requires a maximum free w/c of 0.45 and minimum cementitious content of 320 kg/m3 to maintain low permeability and resist chloride ingress.
**Common Mistakes:** Using a w/c ratio of 0.50 for coastal Mumbai or coastal Chennai RCC structures.
**Practical Site Relevance:** Key specification audit during RMC mix design approval.
---

### Q21. What is the primary function of Cover Blocks in reinforced concrete execution?
- [ ] To increase the dead load of the structure
- [ ] To maintain the precise design distance between the outer rebar and formwork face, protecting steel from corrosion, fire, and moisture
- [ ] To bond the rebar to formwork panels
- [ ] To decorate the concrete surface

**Correct Answer:** `To maintain the precise design distance between the outer rebar and formwork face, protecting steel from corrosion, fire, and moisture`
**Difficulty:** Easy
**Standard Reference:** IS 456 Clause 26.4 / SP 34
**Units & Assumptions:** Nominal cover in mm (Slab: 20mm, Beam: 25mm, Column: 40mm, Footing: 50mm).
**Technical Explanation:** Cover blocks ensure concrete paste completely encapsulates reinforcement. Inadequate cover leads to rapid carbonation, chloride penetration, steel rebar rusting, spalling, and catastrophic structural failure.
**Common Mistakes:** Using broken brick bats or wooden blocks as cover spacers (which absorb water and create moisture conduits).
**Practical Site Relevance:** Pre-pour inspection check: factory-made cementitious cover blocks (matching concrete grade) spaced at 1 per sq.m.
---

### Q22. Under IS 13920 (Ductile Design and Detailing of RCC Structures), what is the maximum allowable spacing of special confining hoops in the potential plastic hinge zone of a column?
- [ ] 300 mm
- [ ] Least lateral column dimension / 4, or 6 times smallest longitudinal bar diameter, or 100 mm (whichever is less)
- [ ] 150 mm under all conditions
- [ ] Spacing is not restricted

**Correct Answer:** `Least lateral column dimension / 4, or 6 times smallest longitudinal bar diameter, or 100 mm (whichever is less)`
**Difficulty:** Hard
**Standard Reference:** IS 13920:2016 Clause 7.6.1
**Units & Assumptions:** Spacing in mm; confining length lo >= column depth, 1/6 clear height, or 450 mm.
**Technical Explanation:** In seismic zones III, IV, and V, close stirrup spacing (<= 100mm) confines the concrete core and prevents buckling of longitudinal bars during cyclic earthquake load reversals.
**Common Mistakes:** Providing uniform 200mm stirrup spacing across the entire height of the column.
**Practical Site Relevance:** Critical pre-pour rebar inspection hold point for high-rise residential towers.
---

### Q23. What is the purpose of conducting a 'Phenolphthalein Test' on a cracked or old concrete structural element?
- [ ] To measure concrete compressive strength
- [ ] To determine the depth of carbonation in concrete; uncarbonated concrete turns bright pink/magenta (pH > 9.0), while carbonated concrete remains colorless
- [ ] To test water absorption
- [ ] To detect steel yield strength

**Correct Answer:** `To determine the depth of carbonation in concrete; uncarbonated concrete turns bright pink/magenta (pH > 9.0), while carbonated concrete remains colorless`
**Difficulty:** Moderate
**Standard Reference:** Durability Forensic Testing / BS 1881-201
**Units & Assumptions:** Carbonation depth in mm measured from external surface.
**Technical Explanation:** Atmospheric carbon dioxide neutralizes alkaline calcium hydroxide in concrete paste. When carbonation reaches the rebar level (pH drops below 9.0), the steel's protective passive oxide layer dissolves, initiating aggressive corrosion.
**Common Mistakes:** Confusing carbonation testing with chloride content chemical titrations.
**Practical Site Relevance:** Forensic audit tool used during structural durability investigations and old building refurbishments.
---

### Q24. In high-rise construction, why is chicken wire mesh or alkali-resistant glass fibre mesh installed at the junction between RCC columns/beams and AAC block masonry before plastering?
- [ ] To prevent bird nesting
- [ ] To bridge differential thermal expansion and drying shrinkage strains between dissimilar materials, preventing plaster hairline cracking
- [ ] To act as electrical earthing
- [ ] To reinforce the AAC block structural load capacity

**Correct Answer:** `To bridge differential thermal expansion and drying shrinkage strains between dissimilar materials, preventing plaster hairline cracking`
**Difficulty:** Easy
**Standard Reference:** Finishing Specifications / CPWD Plastering Code
**Units & Assumptions:** Mesh width: minimum 200mm (100mm overlap on RCC, 100mm overlap on masonry).
**Technical Explanation:** RCC and AAC blocks have vastly different thermal expansion coefficients and drying shrinkage rates. Without a reinforcing mesh securely nailed across the interface, differential movement creates straight vertical and horizontal cracks in the finished plaster.
**Common Mistakes:** Applying plaster directly over RCC-masonry joints without mesh or hacking the concrete surface.
**Practical Site Relevance:** Quality Hold Point during pre-plastering inspection to protect Godrej finishing brand standards.
---

### Q25. What is 'Slump Loss' in ready-mix concrete and what is the approved method for restoring workability on site?
- [ ] Water evaporating; add 20 liters of water into the transit mixer drum immediately
- [ ] Natural loss of workability over transit time due to cement hydration; workability may only be restored by adding an approved site dosage of superplasticizer under QC engineer supervision
- [ ] Rebar settling in the slab
- [ ] Reject the truck immediately without testing

**Correct Answer:** `Natural loss of workability over transit time due to cement hydration; workability may only be restored by adding an approved site dosage of superplasticizer under QC engineer supervision`
**Difficulty:** Moderate
**Standard Reference:** IS 4926 Clause 6.4 / IS 456
**Units & Assumptions:** Slump in mm; superplasticizer dosage in liters per transit mixer.
**Technical Explanation:** Adding water on site (re-tempering) violates the design w/c ratio, drastically reduces compressive strength, and increases shrinkage cracking. Workability can only be recovered using approved compatible chemical admixtures.
**Common Mistakes:** Allowing pump operators or transit drivers to add hose water to 'make concrete flow better'.
**Practical Site Relevance:** Strict quality governance hold point at the concrete pump hopper.
---

### Q26. What is the standard tolerance for concrete cube compressive strength test specimen dimensions under IS 516?
- [ ] +/- 10 mm
- [ ] +/- 2 mm (150 mm +/- 2 mm)
- [ ] +/- 5 mm
- [ ] +/- 0.1 mm

**Correct Answer:** `+/- 2 mm (150 mm +/- 2 mm)`
**Difficulty:** Moderate
**Standard Reference:** IS 516 (Part 1 / Sec 1)
**Units & Assumptions:** Specimen size: 150 mm x 150 mm x 150 mm +/- 2 mm.
**Technical Explanation:** Moulds must produce cubes within +/- 2mm of nominal dimensions with face flatness tolerance of 0.03mm. Out-of-square or non-parallel cube faces generate eccentric loading that artificially reduces measured crushing strength.
**Common Mistakes:** Using worn, distorted, or un-oiled steel cube moulds that produce warped test specimens.
**Practical Site Relevance:** Routine site laboratory quality audit by Assistant Manager.
---

### Q27. Under IS 456 Clause 11.3, what is the minimum formwork stripping time for vertical formwork of columns, walls, and beams when ordinary Portland cement is used?
- [ ] 4 to 6 hours
- [ ] 16 to 24 hours
- [ ] 3 days
- [ ] 7 days

**Correct Answer:** `16 to 24 hours`
**Difficulty:** Easy
**Standard Reference:** IS 456:2000 Clause 11.3 Table 1
**Units & Assumptions:** Hours after concreting under normal ambient temperatures (> 15 deg C).
**Technical Explanation:** Vertical forms carry no dead load from the concrete (unlike soffit forms). Stripping after 16 to 24 hours permits vertical panel re-cycling while preventing surface edge damage.
**Common Mistakes:** Stripping vertical columns in 8 hours during cold winter weather (< 10 deg C), causing corner crumbling and surface spalling.
**Practical Site Relevance:** Formwork cycling permit issuance by the Assistant Manager.
---

### Q28. What is the purpose of conducting a 'Pre-Pour Meeting' prior to a major mass concrete pour (e.g. 500 cu.m raft)?
- [ ] To celebrate project milestones
- [ ] To align batching plant production rates, transit mixer cycle times, concrete pump backups, electrical generators, lighting, testing personnel, and traffic police clearances
- [ ] To negotiate contractor billing rates
- [ ] To draft marketing press releases

**Correct Answer:** `To align batching plant production rates, transit mixer cycle times, concrete pump backups, electrical generators, lighting, testing personnel, and traffic police clearances`
**Difficulty:** Easy
**Standard Reference:** Construction Operations & Pour Planning
**Units & Assumptions:** Pre-pour logistics coordination protocol.
**Technical Explanation:** Mass pours cannot be stopped once started without creating cold joints. The pre-pour meeting ensures continuous concrete delivery, redundant pump units on standby, cube mould readiness, and emergency lighting.
**Common Mistakes:** Starting a 500 m3 pour with a single concrete pump and no contingency batching plant.
**Practical Site Relevance:** Core operational leadership responsibility for Assistant Manager Civil Execution.
---

### Q29. What is 'Cold Joint' in reinforced concrete execution and how is it prevented?
- [ ] Concrete poured in winter; prevented with heaters
- [ ] A discontinuity formed when fresh concrete is placed against an earlier batch that has already attained initial set; prevented by vibrating across the layer interface before initial setting occurs
- [ ] A expansion joint for thermal movement
- [ ] A joint between precast elements

**Correct Answer:** `A discontinuity formed when fresh concrete is placed against an earlier batch that has already attained initial set; prevented by vibrating across the layer interface before initial setting occurs`
**Difficulty:** Moderate
**Standard Reference:** IS 456 Clause 13.3 / ACI 304
**Units & Assumptions:** Time limit: layer placement within initial setting time (typically 60-90 mins).
**Technical Explanation:** Cold joints create planes of structural weakness and water leakage pathways. If a delivery delay exceeds the initial setting time, the surface must be treated as a formal construction joint (chipping, cleaning, bonding slurry applied).
**Common Mistakes:** Vibrating fresh concrete into already-hardened concrete, which shatters the forming crystal matrix without bonding.
**Practical Site Relevance:** Direct site vigilance during monolithic floor casting.
---

### Q30. What is the permissible surface level variation for concrete floor slabs intended for thin-set tile flooring?
- [ ] +/- 25 mm over 3 meters
- [ ] +/- 3 mm to 5 mm under a 3-meter straight edge
- [ ] +/- 15 mm
- [ ] Surface level is unconstrained

**Correct Answer:** `+/- 3 mm to 5 mm under a 3-meter straight edge`
**Difficulty:** Moderate
**Standard Reference:** IS 456 Clause 20 / Flooring Substrate Standards
**Units & Assumptions:** Gap under a 3m straight edge in mm.
**Technical Explanation:** Thin-set tile adhesive cannot compensate for large undulations. Slab screeding must achieve +/- 3mm over 3m to avoid expensive self-leveling topping compounds later.
**Common Mistakes:** Accepting wave-like slab finishes from rough bull floating, shifting the cost burden to the finishing contractor.
**Practical Site Relevance:** Post-pour slab levelling audit conducted with a 3m aluminum straight edge and laser level.
---

### Q31. What is the standard loading rate for compressive strength testing of 150mm concrete cubes in a compression testing machine (CTM) under IS 516?
- [ ] 1.0 kN/s
- [ ] 140 kg/sq.cm/min (approx 5.2 kN/s or 0.2 to 0.4 N/mm2/s)
- [ ] 20 kN/s
- [ ] Rapid shock loading in 5 seconds

**Correct Answer:** `140 kg/sq.cm/min (approx 5.2 kN/s or 0.2 to 0.4 N/mm2/s)`
**Difficulty:** Moderate
**Standard Reference:** IS 516 (Part 1 / Sec 1) Clause 5.5
**Units & Assumptions:** Loading rate: 140 kg/cm2/min = 0.23 N/mm2/s = 5.2 kN/s for 150mm cube.
**Technical Explanation:** Applying load too rapidly yields falsely high apparent compressive strength (viscous resistance); loading too slowly yields lower strength due to creep microcracking. The standard rate is 140 kg/cm2/min without shock.
**Common Mistakes:** Rushing CTM crushing by manually opening the oil valve at maximum speed to crush 20 cubes in 5 minutes.
**Practical Site Relevance:** Auditing site laboratory testing compliance during monthly QA/QC reviews.
---

### Q32. What is the purpose of conducting a 'Core Test' on hardened concrete under IS 516 Part 4?
- [ ] To measure concrete density only
- [ ] To obtain direct physical specimens of in-situ concrete when cube results fail or when structural concrete quality is disputed
- [ ] To test chemical admixtures
- [ ] To measure moisture evaporation

**Correct Answer:** `To obtain direct physical specimens of in-situ concrete when cube results fail or when structural concrete quality is disputed`
**Difficulty:** Moderate
**Standard Reference:** IS 516 (Part 4) / IS 456 Clause 17.4
**Units & Assumptions:** Core diameter: minimum 3 times maximum aggregate size (typically 100mm dia); L/D ratio between 1.0 and 2.0.
**Technical Explanation:** Core testing is the definitive forensic test for in-situ strength. Under IS 456 cl 17.4.3, concrete in the member represented by a core test is considered acceptable if the average equivalent cube strength is at least 85% of characteristic strength f_ck, and no individual core is less than 75% of f_ck.
**Common Mistakes:** Extracting 50mm cores for concrete containing 20mm aggregate, violating the 3*d_max ratio.
**Practical Site Relevance:** Final forensic step before structural de-rating or column jacketing decisions.
---

### Q33. What is 'Bleeding' in fresh concrete and what primary defect does it cause in high-rise floor slabs?
- [ ] Loss of colored pigment
- [ ] Upward migration of free water towards the surface, creating a weak, porous, powdery surface layer (laitance) with low abrasion resistance
- [ ] Aggregate settling to the bottom causing zero voids
- [ ] Concrete freezing

**Correct Answer:** `Upward migration of free water towards the surface, creating a weak, porous, powdery surface layer (laitance) with low abrasion resistance`
**Difficulty:** Moderate
**Standard Reference:** IS 456 Clause 13.3 / Concrete Technology
**Units & Assumptions:** Bleeding capacity and rate measured per ASTM C232.
**Technical Explanation:** Bleeding occurs when solids settle under gravity, pushing excess water upward. Finishing wet bleed water creates a fragile surface layer of cement laitance that later dusts, crazes, and debonds from floor screeds.
**Common Mistakes:** Troweling and finishing slab surfaces while bleed water is still standing on top.
**Practical Site Relevance:** Inspection checkpoints during laser screeding and power floating of monolithic floors.
---

### Q34. What is the 'Rebound Hammer Test' (Schmidt Hammer) measuring when applied to a concrete column per IS 516 Part 5 Section 4?
- [ ] Internal ultrasonic wave speed
- [ ] Surface hardness, which correlates empirically with compressive strength when calibrated against core or cube results
- [ ] Moisture percentage at 100mm depth
- [ ] Steel rebar yield strength

**Correct Answer:** `Surface hardness, which correlates empirically with compressive strength when calibrated against core or cube results`
**Difficulty:** Easy
**Standard Reference:** IS 516 (Part 5 / Sec 4)
**Units & Assumptions:** Rebound number (R); dimensionless index (typically 20 to 50).
**Technical Explanation:** The rebound hammer measures the rebound of a spring-driven mass impacting a smooth concrete surface. It tests only the outer 20-30mm shell and is sensitive to surface carbonation, moisture, and local aggregate particles.
**Common Mistakes:** Relying on rebound hammer alone to condemn or accept structural concrete without core or UPV correlation.
**Practical Site Relevance:** Rapid screening tool used during non-destructive forensic quality audits.
---

### Q35. In finishing quality governance, what is the maximum allowable gap under a 2-meter straight edge for internal wall plastering before paint application?
- [ ] 10 mm
- [ ] 3 mm
- [ ] 15 mm
- [ ] Plaster flatness is not measured

**Correct Answer:** `3 mm`
**Difficulty:** Moderate
**Standard Reference:** IS 1661 (Code of Practice for Plastering) / Godrej Finishing Manual
**Units & Assumptions:** Gap in mm under a 2m straight edge applied vertically and diagonally.
**Technical Explanation:** Internal plaster must be plumb, square at 90-degree internal corners, and flat within 3mm under a 2m straight edge. Larger undulations cast visible shadows under artificial downlighting.
**Common Mistakes:** Checking plaster visually with naked eye without applying a straight edge and spirit level.
**Practical Site Relevance:** Quality Hold Point before handing over walls to the painting and joinery subcontractors.
---

