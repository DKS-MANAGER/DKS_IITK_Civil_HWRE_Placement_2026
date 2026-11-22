# Full-Length Mock Technical Test (Timed 60-Minute Simulation)
## Comprehensive Assessment: 30 MCQs + 2 SQL Challenges + 1 System Design Scenario

---

### Instructions for Candidate
- **Total Duration**: 60 Minutes
- **Structure**:
  - Section 1: 30 Objective Multiple Choice Questions (30 Marks, ~30 mins)
  - Section 2: 2 Hands-on SQL Queries (20 Marks, ~15 mins)
  - Section 3: 1 System Design Architecture Scenario (20 Marks, ~15 mins)
- **Passing Cutoff**: 55 / 70 (78.5%)

---

### Section 1: 30 Objective Multiple Choice Questions

1. **Which of the following represents the correct sequence of vehicle body painting?**
   - A) Topcoat -> Primer -> Cathodic Electrodeposition (CED) -> Clearcoat
   - B) Pretreatment -> Cathodic Electrodeposition (CED) -> Primer -> Basecoat -> Clearcoat
   - C) Clearcoat -> Primer -> Electrodeposition -> Basecoat
   - D) Primer -> Topcoat -> CED -> Sealing
   - *Answer: B (Pretreatment cleans and phosphating prepares steel; CED prevents corrosion; Primer smooths surface; Basecoat provides color; Clearcoat provides UV and scratch protection).*

2. **If an assembly station operates with Availability = 0.85, Performance = 0.90, and Quality = 0.95, what is its OEE?**
   - A) 85.0%
   - B) 72.68%
   - C) 90.0%
   - D) 76.5%
   - *Answer: B ($0.85 \times 0.90 \times 0.95 = 0.72675 \approx 72.68\%$)*.

3. **Which SAP movement type records the consumption of raw materials against a production order (backflushing)?**
   - A) Movement Type 101
   - B) Movement Type 261
   - C) Movement Type 301
   - D) Movement Type 501
   - *Answer: B (Movement 261 issues goods to a production order; Movement 101 receives finished goods).*

4. **In the ANSI/ISA-95 framework, which level governs direct closed-loop machine control (PLCs, DCS)?**
   - A) Level 0
   - B) Level 1
   - C) Level 2
   - D) Level 3
   - *Answer: C (Level 2 is direct control including PLCs, SCADA, and DCS; Level 3 is MES; Level 4 is ERP).*

5. **Which protocol uses a topic-based publish/subscribe model with low 2-byte header overhead?**
   - A) Modbus RTU
   - B) HTTP/1.1
   - C) MQTT
   - D) OPC-DA
   - *Answer: C (MQTT is designed specifically for lightweight pub/sub telemetry over unreliable networks).*

6. **What is the mathematical relationship between Takt Time and customer demand?**
   - A) $\text{Takt Time} = \text{Demand} / \text{Operating Time}$
   - B) $\text{Takt Time} = \text{Net Available Operating Time} / \text{Customer Demand Quantity}$
   - C) $\text{Takt Time} = \text{Cycle Time} \times \text{Buffer Size}$
   - D) $\text{Takt Time} = \text{Lead Time} - \text{WIP}$
   - *Answer: B (Takt Time is the pace of production required to satisfy customer demand).*

7. **What does the shape parameter $\beta > 1$ in a Weibull failure distribution indicate?**
   - A) Constant failure rate (random external shocks)
   - B) Decreasing failure rate (infant mortality / burn-in)
   - C) Increasing failure rate (wear-out / mechanical aging)
   - D) Zero failure probability
   - *Answer: C ($\beta > 1$ models wear-out failure; $\beta = 1$ is exponential/constant; $\beta < 1$ is infant mortality).*

8. **Which SQL window function retrieves the next row's value within a partition?**
   - A) `LAG()`
   - B) `LEAD()`
   - C) `FIRST_VALUE()`
   - D) `NTILE()`
   - *Answer: B (`LEAD()` looks ahead to subsequent rows).*

9. **In Python CPython, why does multi-threading not speed up CPU-bound array computations?**
   - A) Python threads run on the GPU.
   - B) The Global Interpreter Lock (GIL) allows only one native thread to execute Python bytecode at a time.
   - C) Operating systems limit Python to 1 core.
   - D) Python does not support threads.
   - *Answer: B (The GIL serializes execution of Python bytecode across threads).*

10. **What is the primary function of an Automotive SPICE (ASPICE) assessment?**
    - A) Calculating vehicle crash safety ratings.
    - B) Assessing software engineering process capability and maturity among automotive suppliers.
    - C) Designing aerodynamic wind tunnels.
    - D) Managing supplier billing payments.
    - *Answer: B (ASPICE evaluates supplier software development lifecycle maturity).*

11. **In an EV battery assembly line, what does the Hi-Pot test verify?**
    - A) Maximum battery driving speed
    - B) High-voltage electrical insulation integrity and dielectric breakdown resistance
    - C) Chemical purity of lithium electrolyte
    - D) Torque on casing bolts
    - *Answer: B (Hi-Pot tests dielectric insulation withstand between high-voltage circuits and vehicle ground).*

12. **Under EU Battery Passport mandates, which metric must be declared for industrial and EV batteries $> 2\text{ kWh}$?**
    - A) Car stereo volume
    - B) Lifecycle carbon footprint declaration ($\text{kg }\text{CO}_2\text{e/kWh}$) and recycled material content
    - C) Passenger seat fabric type
    - D) Maximum tire pressure
    - *Answer: B (EU Battery Regulation 2023/1542 mandates lifecycle carbon footprints and recycled content tracking).*

13. **Which normal form eliminates transitive dependencies on non-prime attributes?**
    - A) First Normal Form (1NF)
    - B) Second Normal Form (2NF)
    - C) Third Normal Form (3NF)
    - D) BCNF
    - *Answer: C (3NF requires 2NF and mandates that no non-prime attribute is transitively dependent on the primary key).*

14. **In assembly line balancing, what is "Line Starvation"?**
    - A) Workers not having lunch breaks.
    - B) A downstream station remaining idle because an upstream bottleneck has not released parts.
    - C) Running out of raw sheet metal in the warehouse.
    - D) Cutting power to the plant.
    - *Answer: B (Starvation occurs when downstream stations wait with idle capacity for upstream parts).*

15. **What is the difference between an EBOM and an MBOM?**
    - A) EBOM is electronic; MBOM is manual.
    - B) EBOM represents functional design architecture; MBOM represents chronological manufacturing sequence and consumables.
    - C) EBOM applies only to electric cars; MBOM applies to motorbikes.
    - D) There is no distinction.
    - *Answer: B (EBOM is authored in PLM by designers; MBOM is authored in MES/ERP for shop-floor assembly).*

16. **Which command in Git creates a new branch and switches to it in one step?**
    - A) `git branch -n <name>`
    - B) `git checkout -b <name>`
    - C) `git merge <name>`
    - D) `git commit -b <name>`
    - *Answer: B (`git checkout -b <name>` or `git switch -c <name>`).*

17. **What is the purpose of an Andon light tower in a lean manufacturing cell?**
    - A) Illuminating the floor for night cleaners.
    - B) Visually signaling operational status and alerting supervisors to line stoppages or defects.
    - C) Decorative branding.
    - D) Warning drivers outside the plant.
    - *Answer: B (Andon provides immediate visual escalation of station anomalies).*

18. **In Python, what is the time complexity of appending an element to a `collections.deque`?**
    - A) $O(1)$
    - B) $O(N)$
    - C) $O(\log N)$
    - D) $O(N^2)$
    - *Answer: A (`deque` offers $O(1)$ time complexity for appends and pops at both ends).*

19. **What is the formula for Process Capability Index $C_{pk}$?**
    - A) $C_{pk} = (\text{USL} - \text{LSL}) / 6\sigma$
    - B) $C_{pk} = \min\left(\frac{\text{USL} - \mu}{3\sigma}, \frac{\mu - \text{LSL}}{3\sigma}\right)$
    - C) $C_{pk} = \mu / \sigma$
    - D) $C_{pk} = 3\sigma / (\text{USL} - \mu)$
    - *Answer: B ($C_{pk}$ measures capability accounting for process centering).*

20. **Which tool is used to analyze frequency components in a machine vibration time-series signal?**
    - A) Linear Regression
    - B) Fast Fourier Transform (FFT)
    - C) K-Means Clustering
    - D) Binary Search
    - *Answer: B (FFT transforms time-domain signals into frequency-domain spectra).*

21. **What is B2MML?**
    - A) A battery chemical formula
    - B) Business to Manufacturing Markup Language, implementing ISA-95 data models in XML/JSON
    - C) A mechanical CAD file format
    - D) A machine tool warranty standard
    - *Answer: B (B2MML standardizes transactions between ERP and MES).*

22. **In SQL, what is the result of `COUNT(*)` vs `COUNT(column)` on a column containing NULLs?**
    - A) They are always identical.
    - B) `COUNT(*)` counts all rows including NULLs; `COUNT(column)` counts only non-null values.
    - C) `COUNT(column)` throws a runtime error on NULLs.
    - D) `COUNT(*)` ignores NULLs.
    - *Answer: B (`COUNT(*)` tallies table rows; `COUNT(col)` excludes nulls).*

23. **What does the acronym MTTR stand for?**
    - A) Maximum Time To Run
    - B) Mean Time To Repair
    - C) Machine Total Torque Rating
    - D) Manufacturing Takt Time Ratio
    - *Answer: B (Mean Time To Repair evaluates maintenance maintainability).*

24. **In discrete event simulation, what is the primary cause of dynamic line bottlenecks?**
    - A) High electricity bills
    - B) Stochastic cycle time variance and buffer capacity limits causing coupled blocking and starving
    - C) Fixed machine names
    - D) Using SQL databases
    - *Answer: B (Variance in cycle times combined with finite buffers creates non-linear queuing).*

25. **Which protocol bridges legacy serial RS-485 devices into TCP/IP networks?**
    - A) Modbus TCP Gateway
    - B) CAN-FD
    - C) Bluetooth LE
    - D) SAS
    - *Answer: A (Modbus gateways encapsulate serial RTU packets into standard Ethernet frames).*

26. **What is Poka-Yoke?**
    - A) A Japanese statistical distribution
    - B) Mistake-proofing mechanism preventing operator error
    - C) A type of robotic welding arm
    - D) An inventory accounting method
    - *Answer: B (Poka-Yoke physically or digitally prevents errors).*

27. **What is the difference between `DELETE` and `DROP` in SQL?**
    - A) `DELETE` removes table data rows while preserving schema; `DROP` destroys the entire table structure and catalog entry.
    - B) `DROP` is temporary; `DELETE` is permanent.
    - C) `DELETE` cannot use a `WHERE` clause.
    - D) There is no difference.
    - *Answer: A (`DELETE` is DML removing rows; `DROP` is DDL removing the table).*

28. **Under ISO 26262, what is the highest Automotive Safety Integrity Level?**
    - A) ASIL A
    - B) ASIL B
    - C) ASIL C
    - D) ASIL D
    - *Answer: D (ASIL D mandates the highest functional safety rigor).*

29. **What is a "Store-and-Forward" mechanism in IIoT edge gateways?**
    - A) Storing retail inventory in factory warehouses
    - B) Buffering sensor telemetry locally during network outages and replaying upon reconnection without data loss
    - C) Storing paper manuals in desks
    - D) Forwarding emails to managers
    - *Answer: B (Store-and-Forward prevents telemetry gaps during network disconnections).*

30. **In Python, what is the output of `type((1,))`?**
    - A) `<class 'int'>`
    - B) `<class 'tuple'>`
    - C) `<class 'list'>`
    - D) `<class 'set'>`
    - *Answer: B (The trailing comma constructs a single-element tuple).*

---

### Section 2: Hands-on SQL Challenges

#### SQL Problem 1: Rolling 3-Day OEE by Machine
Write a SQL query calculating 3-day moving average OEE for each machine in `machine_oee_daily`.
```sql
SELECT
    machine_id,
    production_date,
    oee_pct,
    ROUND(
        AVG(oee_pct) OVER (
            PARTITION BY machine_id 
            ORDER BY production_date 
            ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
        ), 
        2
    ) AS rolling_3day_avg_oee
FROM machine_oee_daily
ORDER BY machine_id, production_date;
```

#### SQL Problem 2: Top 3 Scrap Stations by Week
Use `DENSE_RANK()` to identify the top 3 stations producing the highest scrap units per production week.
```sql
WITH weekly_scrap AS (
    SELECT
        station_id,
        DATE_TRUNC('week', production_date) AS prod_week,
        SUM(scrap_units) AS total_scrap
    FROM station_production_logs
    GROUP BY station_id, DATE_TRUNC('week', production_date)
)
SELECT
    station_id,
    prod_week,
    total_scrap,
    DENSE_RANK() OVER (
        PARTITION BY prod_week 
        ORDER BY total_scrap DESC
    ) AS scrap_rank
FROM weekly_scrap
WHERE total_scrap > 0
QUALIFY DENSE_RANK() OVER (PARTITION BY prod_week ORDER BY total_scrap DESC) <= 3
ORDER BY prod_week DESC, scrap_rank;
```

---

### Section 3: Industrial Architecture Scenario

#### Scenario: Real-Time Torque Verification Architecture
**Problem**: An automotive OEM needs to prevent vehicles from leaving Station 42 (Seatbelt Bolt Fastening) if bolt torque falls outside 45 ± 3 Nm.
**Architectural Solution**:
1. **Physical & Level 1/2**: Atlas Copco DC electric nutrunner equipped with torque transducer and angle encoder communicates via Open Protocol over Ethernet to edge IPC.
2. **Level 3 (MES)**: Station 42 RFID reader reads vehicle chassis VIN upon pallet entry, querying build recipe. MES sends PSET parameter (45 Nm, angle 120°) to nutrunner controller.
3. **Interlock Logic**: If measured torque is $< 42 \text{ Nm}$ or $> 48 \text{ Nm}$, the nutrunner sends `NOK` signal to PLC over PROFINET. PLC engages pneumatic pallet clamp, physically preventing conveyor transfer.
4. **Digital Record**: MES logs timestamp, VIN, operator ID, and torque value into PostgreSQL table `torque_genealogy_log`, transmitting confirmation to SAP S/4HANA via B2MML.
