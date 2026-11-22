# Quantitative Aptitude, Logical Reasoning & Data Interpretation

## Assessment Guide with Detailed Step-by-Step Solutions for LTIMindtree 2026



---



### Section 1: Quantitative Aptitude High-Frequency Topics



#### Problem 1: Time, Speed & Assembly Line Conveyor Synchronization

*Problem*: An overhead electrified monorail (EMS) conveyor in an automotive plant travels at a constant speed of $0.8 \text{ m/s}$. Stations are spaced $12 \text{ meters}$ apart. A vehicle chassis takes $45 \text{ seconds}$ of stationary work time at Station A. If the conveyor operates continuously and uses accumulation stop gates, what is the maximum throughput in Jobs Per Hour (JPH) assuming a transit time of $\Delta t = d/v$ and stationary work time $t_w$?

*Solution*:

1. Transit time between stations:

   $$t_{\text{transit}} = \frac{12 \text{ m}}{0.8 \text{ m/s}} = 15 \text{ seconds}$$

2. Total cycle pitch time per station:

   $$t_{\text{pitch}} = t_w + t_{\text{transit}} = 45 \text{ s} + 15 \text{ s} = 60 \text{ seconds / unit}$$

3. Jobs Per Hour (JPH):

   $$\text{JPH} = \frac{3600 \text{ seconds/hour}}{60 \text{ seconds/job}} = \mathbf{60 \text{ JPH}}$$



#### Problem 2: Profit, Loss & Supplier SCM Margins

*Problem*: A Tier-1 supplier produces an aluminium steering knuckle at a manufacturing cost of ₹1,400. They mark up the product by 25% when selling to the OEM. During annual contract negotiations, the OEM demands a 10% volume discount on the invoice price. If the supplier's raw material cost rises by 5% simultaneously, what is the supplier's new percentage profit margin on manufacturing cost?

*Solution*:

1. Original Marked / Selling Price:

   $$\text{SP}_{\text{orig}} = 1400 \times 1.25 = ₹1,750$$

2. Discounted Selling Price (10% discount):

   $$\text{SP}_{\text{new}} = 1750 \times (1 - 0.10) = ₹1,575$$

3. Increased Manufacturing Cost (5% cost inflation):

   $$\text{Cost}_{\text{new}} = 1400 \times 1.05 = ₹1,470$$

4. New Profit Margin:

   $$\text{Profit} = 1575 - 1470 = ₹105$$

   $$\text{Profit \%} = \frac{105}{1470} \times 100 = \frac{1}{14} \times 100 \approx \mathbf{7.14\%}$$



#### Problem 3: Permutations & Automotive Paint Sequencing

*Problem*: A paint shop robot has to sequence 5 distinct car bodies arriving in a buffer: 2 Red, 2 Blue, and 1 White. If the two Red cars must NEVER be painted consecutively to prevent pigment nozzle clogging, how many distinct visual paint sequences are possible?

*Solution*:

1. Total unrestricted permutations of 5 bodies with duplicates:

   $$N_{\text{total}} = \frac{5!}{2! \times 2! \times 1!} = \frac{120}{4} = 30$$

2. Group the two Red cars into a single block $(RR)$:

   Now we arrange 4 items: $(RR)$, Blue, Blue, White:

   $$N_{\text{together}} = \frac{4!}{2! \times 1!} = \frac{24}{2} = 12$$

3. Sequences where Red cars are NOT consecutive:

   $$N = N_{\text{total}} - N_{\text{together}} = 30 - 12 = \mathbf{18 \text{ sequences}}$$



---



### Section 2: Logical Reasoning & Deductive Logic



#### Problem 4: Shop-Floor Machine Fault Syllogism

*Statements*:

1. All robotic weld cells with vibration $> 5 \text{ mm/s}$ require urgent maintenance.

2. Some high-speed stamping presses are robotic weld cells.

3. No asset requiring urgent maintenance can operate in Shift 3.



*Conclusions*:

- I. Some high-speed stamping presses cannot operate in Shift 3 if their vibration $> 5 \text{ mm/s}$.

- II. All robotic weld cells operate in Shift 3.

- III. No high-speed stamping press requires urgent maintenance.



*Analysis*:

- From (1) and (3): Any robotic weld cell with vibration $> 5 \text{ mm/s}$ cannot operate in Shift 3.

- From (2): Stamping presses that are robotic weld cells and have high vibration fall under this restriction. Therefore, **Conclusion I follows**.

- Conclusion II is false because cells requiring maintenance cannot operate.

- Conclusion III is an unwarranted generalization.

*Answer*: **Only Conclusion I follows.**



---



### Section 3: Data Interpretation (DI) for Manufacturing Operations



#### Shift Performance Table (Stamping Press Line):

| Shift | Planned Operating Time (Min) | Breakdown Downtime (Min) | Target Units | Actual Produced | Scrap Units |

| :--- | :--- | :--- | :--- | :--- | :--- |

| **Morning (A)** | 480 | 36 | 600 | 540 | 12 |

| **Evening (B)** | 480 | 48 | 600 | 510 | 25 |

| **Night (C)** | 450 | 60 | 550 | 460 | 30 |



*Question*: Which shift achieved the highest Quality Rate, and what is the plant's aggregate Scrap Percentage across all three shifts?

*Solution*:

1. Quality Rate = $(\text{Actual Produced} - \text{Scrap}) / \text{Actual Produced}$:

   - Shift A: $(540 - 12) / 540 = 528 / 540 = \mathbf{97.78\%}$

   - Shift B: $(510 - 25) / 510 = 485 / 510 = 95.10\%$

   - Shift C: $(460 - 30) / 460 = 430 / 460 = 93.48\%$

   *Shift A achieved the highest Quality Rate.*

2. Aggregate Scrap Percentage:

   - Total Produced $= 540 + 510 + 460 = 1,510 \text{ units}$.

   - Total Scrap $= 12 + 25 + 30 = 67 \text{ units}$.

   $$\text{Scrap \%} = \frac{67}{1510} \times 100 = \mathbf{4.44\%}$$

