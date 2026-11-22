# Technical Assessment Question Bank: Project Planning & CPM Scheduling
> **Primary Standards:** CPM / PERT / EVM Principles (IS 14580 / ISO 21508)

Total Questions: 30
---

### Q1. What is the defining mathematical relationship for Total Float (TF) of an activity in Critical Path Method (CPM)?
- [ ] TF = EF - ES
- [ ] TF = LS - ES = LF - EF
- [ ] TF = ES_successor - EF
- [ ] TF = LF - ES - 2 * Duration

**Correct Answer:** `TF = LS - ES = LF - EF`
**Difficulty:** Moderate
**Standard Reference:** CPM Network Fundamentals / IS 14580
**Units & Assumptions:** Working days; continuous deterministic schedule.
**Technical Explanation:** Total Float represents the maximum allowable delay in an activity from its early start without delaying the overall project completion date. It is calculated as LS - ES or LF - EF.
**Common Mistakes:** Confusing Total Float with Free Float (which affects only successors) or Independent Float.
**Practical Site Relevance:** Directly used by the Assistant Manager to prioritize daily critical path activities and identify activities with buffer capacity.
---

### Q2. How is Free Float (FF) defined in CPM activity network logic?
- [ ] FF = Total Float - Duration
- [ ] FF = min(ES of successors) - EF of current activity
- [ ] FF = LF - LS
- [ ] FF = Total Float / 2

**Correct Answer:** `FF = min(ES of successors) - EF of current activity`
**Difficulty:** Moderate
**Standard Reference:** CPM Network Principles
**Units & Assumptions:** Working days; Finish-to-Start (FS 0) predecessor-successor links.
**Technical Explanation:** Free Float is the duration by which an activity can slip without delaying the early start of any immediate successor activity. It is always less than or equal to Total Float.
**Common Mistakes:** Assuming Free Float can be greater than Total Float, or assuming it delays successor activities.
**Practical Site Relevance:** Allows the site team to reschedule non-critical subcontractor packages without impacting following trades.
---

### Q3. What is Interfering Float (IF) in network analysis?
- [ ] IF = Total Float - Free Float
- [ ] IF = Free Float - Independent Float
- [ ] IF = Total Float + Free Float
- [ ] IF = Total Float / Duration

**Correct Answer:** `IF = Total Float - Free Float`
**Difficulty:** Hard
**Standard Reference:** Project Controls & Scheduling Principles
**Units & Assumptions:** Working days; network topology based on CPM node logic.
**Technical Explanation:** Interfering Float is that portion of the Total Float which, if consumed by an activity, will reduce the float available to subsequent activities without delaying the final project completion. Mathematically, IF = TF - FF.
**Common Mistakes:** Thinking interfering float delays the overall project completion date; it only delays successor early starts.
**Practical Site Relevance:** Helps evaluate whether a subcontractor consuming float will squeeze the buffer of subsequent critical trade contractors.
---

### Q4. What is Independent Float (IndF) and what does a negative value indicate in calculation?
- [ ] IndF = max(ES_succ) - min(LF_pred) - Dur; negative means zero float
- [ ] IndF = min(ES_succ) - max(LF_pred) - Dur; negative is conventionally taken as zero
- [ ] IndF = LF - ES - Dur; negative means critical path
- [ ] IndF = Free Float / 2; negative means delay

**Correct Answer:** `IndF = min(ES_succ) - max(LF_pred) - Dur; negative is conventionally taken as zero`
**Difficulty:** Hard
**Standard Reference:** Advanced Network Scheduling Principles
**Units & Assumptions:** Working days; deterministic single-duration network.
**Technical Explanation:** Independent Float is the float available to an activity when its predecessors finish at their latest allowable dates and successors start at their earliest dates. If the formula yields a negative value, Independent Float is taken as 0.
**Common Mistakes:** Reporting negative independent float as a project delay; negative value merely indicates no autonomous buffer exists.
**Practical Site Relevance:** Identifies completely independent activity windows where contractor slippage has zero cascading effect under any schedule scenario.
---

### Q5. In CPM, what is the cost slope formula used to evaluate schedule crashing economics?
- [ ] Cost Slope = Normal Cost / Normal Duration
- [ ] Cost Slope = (Crash Cost - Normal Cost) / (Normal Duration - Crash Duration)
- [ ] Cost Slope = Crash Cost / Crash Duration
- [ ] Cost Slope = (Crash Cost + Normal Cost) / Total Duration

**Correct Answer:** `Cost Slope = (Crash Cost - Normal Cost) / (Normal Duration - Crash Duration)`
**Difficulty:** Moderate
**Standard Reference:** EVM & Cost-Schedule Optimization
**Units & Assumptions:** Cost in INR per day crashed (INR/Day); assumes linear cost-time relationship.
**Technical Explanation:** Cost slope measures the marginal direct cost incurred per unit of time compressed. Crashing begins with the critical activity having the lowest cost slope.
**Common Mistakes:** Crashing non-critical activities or selecting activities with the highest total crash cost rather than lowest cost slope.
**Practical Site Relevance:** Enables the Assistant Manager to recommend the most cost-effective delay recovery intervention to the Project Manager.
---

### Q6. Under PERT, what is the formula for calculating Expected Activity Duration (te) using three-point estimates?
- [ ] te = (to + tm + tp) / 3
- [ ] te = (to + 4*tm + tp) / 6
- [ ] te = (to + 2*tm + tp) / 4
- [ ] te = (2*to + 3*tm + tp) / 6

**Correct Answer:** `te = (to + 4*tm + tp) / 6`
**Difficulty:** Easy
**Standard Reference:** PERT Statistical Scheduling Fundamentals
**Units & Assumptions:** Duration in days/weeks; based on Beta distribution probability density.
**Technical Explanation:** PERT uses a weighted average of optimistic (to), most likely (tm), and pessimistic (tp) estimates where the most likely duration is given a weight of 4.
**Common Mistakes:** Applying simple arithmetic average (to + tm + tp) / 3 or forgetting that the denominator is 6.
**Practical Site Relevance:** Used for estimating high-uncertainty packages such as deep rock excavation or environmental regulatory clearance windows.
---

### Q7. What is the standard deviation (sigma) of an activity duration in PERT analysis?
- [ ] sigma = (tp - to) / 6
- [ ] sigma = (tp - to) / 4
- [ ] sigma = (tp - tm) / 6
- [ ] sigma = (tp + to) / 6

**Correct Answer:** `sigma = (tp - to) / 6`
**Difficulty:** Moderate
**Standard Reference:** PERT Statistical Methods
**Units & Assumptions:** Standard deviation in days; assumes 6 standard deviations span the range between to and tp.
**Technical Explanation:** Assuming the Beta distribution, standard deviation is (tp - to) / 6, and activity variance is ((tp - to) / 6)^2.
**Common Mistakes:** Adding standard deviations directly across path activities rather than summing variances and taking the square root.
**Practical Site Relevance:** Essential for calculating probability of project completion before contractual milestone deadlines.
---

### Q8. What is the primary difference between CPM and PERT?
- [ ] CPM is probabilistic and event-oriented; PERT is deterministic and activity-oriented
- [ ] CPM is deterministic and activity-oriented; PERT is probabilistic and event-oriented
- [ ] CPM applies only to software; PERT applies to construction
- [ ] There is no theoretical or operational difference

**Correct Answer:** `CPM is deterministic and activity-oriented; PERT is probabilistic and event-oriented`
**Difficulty:** Easy
**Standard Reference:** Construction Planning & Scheduling Systems
**Units & Assumptions:** CPM uses single fixed durations; PERT uses 3 stochastic time estimates.
**Technical Explanation:** CPM was developed for repetitive industrial and construction projects with known durations, while PERT was developed for R&D projects with high duration uncertainty.
**Common Mistakes:** Assuming construction projects only use PERT; commercial building contracts strictly mandate CPM network baselines.
**Practical Site Relevance:** Godrej construction schedules (Primavera P6 / MS Project) operate on deterministic CPM logic.
---

### Q9. In Earned Value Management (EVM), what does a Schedule Performance Index (SPI) of 0.88 indicate?
- [ ] Project is 12% ahead of schedule
- [ ] Project is executing physical work at only 88% of the planned schedule rate
- [ ] Project is 12% under budget
- [ ] Project is 88% complete overall

**Correct Answer:** `Project is executing physical work at only 88% of the planned schedule rate`
**Difficulty:** Easy
**Standard Reference:** Earned Value Management Standard (ISO 21508 / PMI)
**Units & Assumptions:** Dimensionless ratio: SPI = EV / PV; values < 1.0 indicate schedule slippage.
**Technical Explanation:** SPI = EV / PV. An SPI of 0.88 means for every 100 rupees of work planned to be completed by the measurement date, only 88 rupees of physical work was actually executed.
**Common Mistakes:** Interpreting SPI as a percentage of total project completion rather than progress rate against planned baseline.
**Practical Site Relevance:** Key metric in the monthly project status report shared with the Regional Project Management Head.
---

### Q10. In EVM, if Earned Value (EV) = Rs. 4.50 Cr and Actual Cost (AC) = Rs. 5.00 Cr, what is the Cost Variance (CV) and Cost Performance Index (CPI)?
- [ ] CV = +Rs. 0.50 Cr, CPI = 1.11
- [ ] CV = -Rs. 0.50 Cr, CPI = 0.90
- [ ] CV = -Rs. 0.50 Cr, CPI = 1.11
- [ ] CV = +Rs. 0.50 Cr, CPI = 0.90

**Correct Answer:** `CV = -Rs. 0.50 Cr, CPI = 0.90`
**Difficulty:** Moderate
**Standard Reference:** EVM Calculation Standards
**Units & Assumptions:** INR Cr; CV = EV - AC; CPI = EV / AC.
**Technical Explanation:** CV = EV - AC = 4.50 - 5.00 = -0.50 Cr (Cost overrun). CPI = 4.50 / 5.00 = 0.90 (Under-performing cost efficiency; 10% overrun).
**Common Mistakes:** Computing CV as AC - EV, which reverses the sign of the variance.
**Practical Site Relevance:** Warns the Project Manager that subcontractor execution costs or material consumption are exceeding budgeted bill of quantities.
---

### Q11. What is the formula for Estimate at Completion (EAC) when current cost performance is expected to continue until project end?
- [ ] EAC = BAC / CPI
- [ ] EAC = BAC - CV
- [ ] EAC = AC + (BAC - EV)
- [ ] EAC = BAC * SPI

**Correct Answer:** `EAC = BAC / CPI`
**Difficulty:** Moderate
**Standard Reference:** EVM Forecasting Formulations
**Units & Assumptions:** Cost in INR; BAC = Budget at Completion.
**Technical Explanation:** When historical cost efficiencies or inefficiencies are expected to persist, EAC = BAC / CPI. If the overrun is an isolated one-off anomaly, EAC = AC + (BAC - EV).
**Common Mistakes:** Using EAC = AC + (BAC - EV) when chronic labor productivity deficits are present.
**Practical Site Relevance:** Used for end-of-quarter budget forecasting and cash-flow allocation across residential project phases.
---

### Q12. What is the Work Breakdown Structure (WBS) 100% Rule in construction project management?
- [ ] All activities must achieve 100% physical completion before billing
- [ ] The WBS must encompass 100% of the project scope defined by the contract and nothing outside it
- [ ] 100% of project staff must approve the baseline schedule
- [ ] The critical path must comprise 100% of the total cost

**Correct Answer:** `The WBS must encompass 100% of the project scope defined by the contract and nothing outside it`
**Difficulty:** Easy
**Standard Reference:** PMI Practice Standard for WBS / ISO 21500
**Units & Assumptions:** Scope hierarchy: Project -> Sub-project -> Milestone -> Work Package -> Activity.
**Technical Explanation:** The 100% rule states that the WBS includes 100% of the work defined by the project scope and captures all deliverables in terms of work to be completed.
**Common Mistakes:** Confusing WBS decomposition with organizational departmental breakdown.
**Practical Site Relevance:** Ensures no essential site scope (e.g. waterproofing testing, shaft core cutting) is omitted from contractor work orders.
---

### Q13. In Precedence Diagramming Method (PDM), what does a Finish-to-Start (FS) relationship with a +3 day lag mean?
- [ ] Successor starts 3 days before predecessor finishes
- [ ] Successor can start only after 3 days have elapsed following predecessor finish
- [ ] Successor finishes 3 days after predecessor starts
- [ ] Both activities must finish simultaneously in 3 days

**Correct Answer:** `Successor can start only after 3 days have elapsed following predecessor finish`
**Difficulty:** Easy
**Standard Reference:** PDM Logic Standards / IS 14580
**Units & Assumptions:** Days; FS + Lag.
**Technical Explanation:** An FS + 3 lag requires that the predecessor finish completely, and an additional waiting buffer of 3 days must elapse before the successor activity can begin (e.g., concrete slab pour finish -> 3-day curing lag -> vertical column shuttering start).
**Common Mistakes:** Confusing positive lag (waiting delay) with negative lag (lead time where activities overlap).
**Practical Site Relevance:** Mandatory scheduling constraint to accommodate technical curing and strength-gain periods before load re-application.
---

### Q14. What is the primary operational purpose of a 3-Week Rolling Look-Ahead Schedule on a high-rise construction site?
- [ ] To replace the contractual baseline schedule
- [ ] To translate master milestones into actionable daily crew tasks, material deliveries, and drawing releases
- [ ] To audit historical financial accounts of the previous month
- [ ] To calculate liquidated damages for subcontracts

**Correct Answer:** `To translate master milestones into actionable daily crew tasks, material deliveries, and drawing releases`
**Difficulty:** Moderate
**Standard Reference:** Lean Construction Institute (Last Planner System) / Project Controls
**Units & Assumptions:** Time horizon: 21 calendar days rolling forward weekly.
**Technical Explanation:** A 3-week look-ahead breaks down upcoming activities into granular daily task targets, verifying that prerequisites (GFC drawings, rebar cutting, formwork panels, cranes) are ready before deployment.
**Common Mistakes:** Treating look-ahead schedules as static documents rather than updating them weekly during coordination huddles.
**Practical Site Relevance:** Direct duty of the Assistant Manager Civil Execution to coordinate weekly look-aheads with PMC and package contractors.
---

### Q15. When fast-tracking a construction project to mitigate delays, what primary trade-off or risk is introduced?
- [ ] Direct project cost decreases immediately
- [ ] Risk of rework, coordination conflicts, and quality compromises increases substantially
- [ ] Critical path total float increases
- [ ] Contractor profit margins are automatically forfeited

**Correct Answer:** `Risk of rework, coordination conflicts, and quality compromises increases substantially`
**Difficulty:** Moderate
**Standard Reference:** Project Scheduling & Delay Management
**Units & Assumptions:** Qualitative project risk assessment.
**Technical Explanation:** Fast-tracking involves performing activities in parallel that were originally planned in sequence. This increases congestion and rework risk if upper design revisions occur.
**Common Mistakes:** Confusing fast-tracking (parallel activities, no direct labor premium) with crashing (adding resources/overtime, higher direct cost).
**Practical Site Relevance:** Crucial site management principle: never compromise structural curing, shoring safety, or QA hold points while fast-tracking.
---

### Q16. What is resource leveling in construction project management?
- [ ] Compressing activity durations to meet a deadline regardless of cost
- [ ] Resolving resource over-allocation by delaying non-critical (or critical) activities within or beyond available float
- [ ] Assigning equal budget to all subcontractors
- [ ] Eliminating all float from the master network

**Correct Answer:** `Resolving resource over-allocation by delaying non-critical (or critical) activities within or beyond available float`
**Difficulty:** Hard
**Standard Reference:** Resource Management & Network Scheduling
**Units & Assumptions:** Resource limits (e.g. crane hook hours/day, pump units).
**Technical Explanation:** Resource leveling is applied when shared site resources are over-allocated. Activities are shifted, which often extends the project critical path.
**Common Mistakes:** Confusing resource leveling (which can change project finish date) with resource smoothing (which only utilizes available float).
**Practical Site Relevance:** Tower crane hook time allocation between rebar lifting, formwork shifting, and blockwork pallets requires daily leveling.
---

### Q17. In CPM scheduling, what defines a 'Critical Path'?
- [ ] The sequence of activities with the highest direct cost
- [ ] The longest continuous path of dependent activities through the network with minimum or zero total float
- [ ] The path containing the largest number of activities
- [ ] The path with the highest safety risk profile

**Correct Answer:** `The longest continuous path of dependent activities through the network with minimum or zero total float`
**Difficulty:** Easy
**Standard Reference:** CPM Network Fundamentals
**Units & Assumptions:** Days; critical path determines shortest possible project duration.
**Technical Explanation:** The critical path represents the longest chain of dependent activities from start to finish. Any delay on any critical path activity directly postpones the handover date.
**Common Mistakes:** Assuming the path with the shortest duration is critical, or that there can only be a single critical path.
**Practical Site Relevance:** The Assistant Manager must inspect and track critical path activities first during daily morning site rounds.
---

### Q18. What is the Daily Progress Report (DPR) primarily designed to capture on site?
- [ ] Contractor financial balance sheets and company tax returns
- [ ] Daily labor deployment by trade, executed physical quantities, equipment status, weather conditions, and critical blockers
- [ ] Architectural schematic concepts for future phases
- [ ] Final snagging certifications for apartment buyers

**Correct Answer:** `Daily labor deployment by trade, executed physical quantities, equipment status, weather conditions, and critical blockers`
**Difficulty:** Easy
**Standard Reference:** Site Execution Reporting Norms
**Units & Assumptions:** Daily reporting cycle; verified by PMC and Developer execution engineers.
**Technical Explanation:** The DPR records actual headcounts (masons, carpenters, fitters, helpers), concrete poured, rebar fixed, formwork stripped, downtime causes, and safety incidents.
**Common Mistakes:** Accepting unverified subcontractor manpower counts without physical muster roll audit.
**Practical Site Relevance:** Core operational deliverable required to validate monthly contractor billing against actual daily output.
---

### Q19. If an activity has Early Start (ES) = Day 12, Early Finish (EF) = Day 20, Late Start (LS) = Day 16, and Late Finish (LF) = Day 24, what is its Total Float and Duration?
- [ ] Duration = 8 days, Total Float = 4 days
- [ ] Duration = 12 days, Total Float = 8 days
- [ ] Duration = 8 days, Total Float = 0 days
- [ ] Duration = 4 days, Total Float = 8 days

**Correct Answer:** `Duration = 8 days, Total Float = 4 days`
**Difficulty:** Moderate
**Standard Reference:** CPM Mathematical Logic
**Units & Assumptions:** Working days; Duration = EF - ES = 20 - 12 = 8; Total Float = LS - ES = 16 - 12 = 4.
**Technical Explanation:** Duration = EF - ES = 20 - 12 = 8 days. Total Float = LS - ES = 16 - 12 = 4 days (or LF - EF = 24 - 20 = 4 days).
**Common Mistakes:** Subtracting ES from LF to find float (24 - 12 = 12, which is activity span, not float).
**Practical Site Relevance:** Standard assessment numerical testing network arithmetic competency.
---

### Q20. What does a negative Total Float in a CPM network indicate?
- [ ] The project is ahead of schedule by that amount
- [ ] The contractual completion milestone has been fixed earlier than the calculated early finish date (Project is behind schedule)
- [ ] The network logic contains circular loops
- [ ] The activities have zero cost slope

**Correct Answer:** `The contractual completion milestone has been fixed earlier than the calculated early finish date (Project is behind schedule)`
**Difficulty:** Hard
**Standard Reference:** Advanced Primavera P6 Scheduling Methodology
**Units & Assumptions:** Negative days; indicates required time recovery.
**Technical Explanation:** Negative float occurs when an external contractual constraint date is earlier than the network calculated early finish date (LF < EF).
**Common Mistakes:** Believing CPM mathematically forbids negative float; constraint dates frequently generate negative float in live commercial schedules.
**Practical Site Relevance:** Signals an immediate need for a formal Catch-Up / Acceleration Plan.
---

### Q21. In Line of Balance (LOB) scheduling, what is the primary visual representation used for repetitive high-rise construction?
- [ ] Circular pie charts of material stock
- [ ] Time-location charts where slopes of lines represent production rates per floor
- [ ] Bar charts with no predecessor logic
- [ ] Fishbone cause-and-effect diagrams

**Correct Answer:** `Time-location charts where slopes of lines represent production rates per floor`
**Difficulty:** Moderate
**Standard Reference:** Repetitive Construction Planning (LOB/Takt Planning)
**Units & Assumptions:** Y-axis: Floor level / Location; X-axis: Time (weeks/months); Slope = Floors/week.
**Technical Explanation:** Line of Balance visualizes repetitive cycles. The slope of each line represents a gang's production rate; converging lines alert managers to trade collisions.
**Common Mistakes:** Using conventional Gantt charts that fail to reveal crew clashes and idle buffer times across repetitive floors.
**Practical Site Relevance:** Optimal method for monitoring typical cycle progress in aluminium formwork high-rise residential construction.
---

### Q22. What is the standard cycle time benchmark for monolithic aluminium formwork (Mivan) construction per typical floor in Indian high-rises?
- [ ] 2 to 3 days per floor
- [ ] 7 to 10 days per floor
- [ ] 20 to 25 days per floor
- [ ] 30 to 45 days per floor

**Correct Answer:** `7 to 10 days per floor`
**Difficulty:** Moderate
**Standard Reference:** High-Rise Construction Execution Industry Benchmarks
**Units & Assumptions:** Working days per typical floor plate (350 to 500 sq.m).
**Technical Explanation:** A well-managed aluminium formwork cycle operates on a 7 to 10 day cadence: De-shuttering & wall rebar (Day 1-2) -> Wall panels & deck shuttering (Day 3-4) -> Slab rebar & electrical conduit (Day 5-6) -> Pre-pour inspection & pour (Day 7) -> Curing/stripping.
**Common Mistakes:** Assuming conventional timber/ply cycle times (18-25 days) apply to Mivan systems.
**Practical Site Relevance:** Core performance indicator for the Assistant Manager monitoring monolithic superstructure progress.
---

### Q23. What is the To-Complete Performance Index (TCPI) based on Budget at Completion (BAC)?
- [ ] TCPI = (BAC - EV) / (BAC - AC)
- [ ] TCPI = (BAC - AC) / (BAC - EV)
- [ ] TCPI = EV / AC
- [ ] TCPI = PV / EV

**Correct Answer:** `TCPI = (BAC - EV) / (BAC - AC)`
**Difficulty:** Hard
**Standard Reference:** PMI Earned Value Management Standard
**Units & Assumptions:** Dimensionless ratio; value > 1.0 means future work must achieve higher efficiency.
**Technical Explanation:** TCPI represents the cost performance efficiency that must be achieved on the remaining work (BAC - EV) to complete the project within the original budget (BAC - AC).
**Common Mistakes:** Inverting numerator and denominator, or confusing BAC target with EAC target.
**Practical Site Relevance:** Evaluates whether contractor claims of 'recovering budget deficits' are realistically achievable.
---

### Q24. What is the difference between a Milestone and an Activity in project planning?
- [ ] Milestones have 1-day duration; activities have > 1 day
- [ ] Milestones represent significant points in time with zero duration and zero resources; activities consume time and resources
- [ ] Milestones are defined only by clients; activities are defined by architects
- [ ] Milestones carry cost but no duration

**Correct Answer:** `Milestones represent significant points in time with zero duration and zero resources; activities consume time and resources`
**Difficulty:** Easy
**Standard Reference:** Project Planning Terminology
**Units & Assumptions:** Duration = 0 days for milestones.
**Technical Explanation:** A milestone marks the achievement of a major event (e.g. 'Raft Concreting Complete', 'Tower Topping Out', 'Occupancy Certificate Received'). It has 0 duration.
**Common Mistakes:** Assigning durations to milestones in scheduling software.
**Practical Site Relevance:** Contractual payment releases and liquidated damage clauses are anchored to project milestones.
---

### Q25. In scheduling delay analysis, what is an 'Excusable Compensable Delay'?
- [ ] Delay caused by contractor poor labor productivity; contractor pays developer
- [ ] Delay caused by developer/client actions (e.g. late GFC drawings, delayed site possession); contractor gets time extension and cost compensation
- [ ] Delay caused by unseasonal rains; contractor gets time extension only without cost
- [ ] Delay caused by subcontractor bankruptcy; no relief given

**Correct Answer:** `Delay caused by developer/client actions (e.g. late GFC drawings, delayed site possession); contractor gets time extension and cost compensation`
**Difficulty:** Moderate
**Standard Reference:** Construction Contract Administration (FIDIC / Standard General Conditions)
**Units & Assumptions:** Contractual delay taxonomy: Excusable vs Non-Excusable; Compensable vs Non-Compensable.
**Technical Explanation:** Excusable compensable delays stem from employer defaults. The contractor is entitled to an Extension of Time (EOT) and financial compensation for site overheads and idling.
**Common Mistakes:** Classifying force majeure (acts of God) as compensable; force majeure is typically excusable but non-compensable.
**Practical Site Relevance:** Assistant Managers must track drawing release dates and site handover dates to avoid developer liability for contractor delay claims.
---

### Q26. What is 'Dummy Activity' in Arrow Diagramming Method (ADM / AOA networks)?
- [ ] An activity representing buffer stock
- [ ] A zero-duration, zero-resource fictitious activity used solely to maintain unique node numbering and logical dependencies
- [ ] An activity executed by an unskilled contractor
- [ ] A placeholder for future scope variations

**Correct Answer:** `A zero-duration, zero-resource fictitious activity used solely to maintain unique node numbering and logical dependencies`
**Difficulty:** Moderate
**Standard Reference:** AOA Network Logic Standards
**Units & Assumptions:** Duration = 0; represented by a dashed arrow.
**Technical Explanation:** In activity-on-arrow diagrams, two events can only be connected directly by one arrow. Dummies maintain logic when multiple activities share start/finish nodes.
**Common Mistakes:** Assuming modern Precedence Diagramming Method (AON) requires dummy activities; PDM eliminates the need for dummies.
**Practical Site Relevance:** Frequently asked in technical tests to evaluate foundational knowledge of network algorithms.
---

### Q27. What is the critical path in a project where Activity A (dur 6d) and B (dur 8d) can start concurrently, followed by C (dur 10d, depends on A) and D (dur 7d, depends on B), both feeding final activity E (dur 5d)?
- [ ] Path A-C-E (Duration = 21 days)
- [ ] Path B-D-E (Duration = 20 days)
- [ ] Path A-D-E (Duration = 18 days)
- [ ] Path B-C-E (Duration = 23 days)

**Correct Answer:** `Path A-C-E (Duration = 21 days)`
**Difficulty:** Moderate
**Standard Reference:** CPM Network Arithmetic
**Units & Assumptions:** Days; Path 1: A(6) + C(10) + E(5) = 21 days. Path 2: B(8) + D(7) + E(5) = 20 days.
**Technical Explanation:** Compare path durations: Path A-C-E = 6 + 10 + 5 = 21 days. Path B-D-E = 8 + 7 + 5 = 20 days. The longest path is A-C-E with 21 days, so A-C-E is the Critical Path. Activity B has 1 day of float.
**Common Mistakes:** Assuming Path B is critical simply because B has a longer initial duration (8d vs 6d), ignoring the total path summation.
**Practical Site Relevance:** Tests the ability to evaluate competing paths across multi-contractor handover interfaces.
---

### Q28. What is the primary objective of Progress Curve (S-Curve) analysis in construction monitoring?
- [ ] To measure concrete slump variation over time
- [ ] To compare cumulative planned progress against cumulative actual progress over the project lifecycle
- [ ] To map tower crane swing radii on site layouts
- [ ] To track daily ambient temperature trends

**Correct Answer:** `To compare cumulative planned progress against cumulative actual progress over the project lifecycle`
**Difficulty:** Easy
**Standard Reference:** Project Controls & Progress Reporting
**Units & Assumptions:** X-axis: Time; Y-axis: Cumulative % completion or cumulative expenditure.
**Technical Explanation:** Construction projects form an 'S' shape over time. Comparing planned vs actual S-curves reveals overall progress health and early slippage trends.
**Common Mistakes:** Expecting progress to be a straight linear 45-degree diagonal line.
**Practical Site Relevance:** Standard graphical exhibit in the Monthly Project Status Report submitted to senior leadership.
---

### Q29. Under the Last Planner System, what metric is calculated weekly to measure planning reliability?
- [ ] Return on Equity (ROE)
- [ ] Percent Plan Complete (PPC)
- [ ] Concrete Cube Failure Rate (CCFR)
- [ ] Contractor Overtime Percentage (COP)

**Correct Answer:** `Percent Plan Complete (PPC)`
**Difficulty:** Moderate
**Standard Reference:** Lean Construction Methodology
**Units & Assumptions:** PPC = (Number of planned tasks completed / Total planned tasks) * 100%.
**Technical Explanation:** PPC measures the percentage of commitments made in the weekly work plan that were actually 100% completed. Reasons for non-completion are logged for continuous improvement.
**Common Mistakes:** Giving partial credit (e.g. 80% complete task counted as 0.8); Last Planner enforces binary scoring (100% or 0).
**Practical Site Relevance:** Enforces 100/0 mindset and weekly operational discipline across site subcontractor supervisors.
---

### Q30. When a contractor submits an RA bill based on 95% physical completion of a milestone that the site team verifies is only 80% complete, what is the correct Assistant Manager response?
- [ ] Approve 95% to maintain good commercial relations with the contractor
- [ ] Certify strictly the verified 80% physical measurement, document the gap, and return the bill for formal adjustment
- [ ] Reject the entire bill and cancel the contract immediately
- [ ] Certify 100% and deduct the difference from retention money

**Correct Answer:** `Certify strictly the verified 80% physical measurement, document the gap, and return the bill for formal adjustment`
**Difficulty:** Moderate
**Standard Reference:** Commercial Governance & Payment Certification Workflow
**Units & Assumptions:** Contractual bill certification protocol.
**Technical Explanation:** The Assistant Manager protects Godrej Properties' capital by certifying strictly verified physical measurements. Over-certification creates developer financial exposure if the contractor abandons the site.
**Common Mistakes:** Approving unearned value under contractor commercial pressure or schedule promises.
**Practical Site Relevance:** Core responsibility extracted from the Summersault JD: ensuring rigorous payment processing and measurement verification.
---

