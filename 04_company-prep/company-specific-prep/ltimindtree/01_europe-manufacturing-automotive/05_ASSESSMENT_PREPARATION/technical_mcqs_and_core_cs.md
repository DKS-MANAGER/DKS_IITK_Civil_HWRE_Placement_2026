# Technical MCQs & Core CS Knowledge Bank
## 50 Multiple Choice Questions across DBMS, Python, SDLC, Data Structures & Industry 4.0

---

### 1. Database Management Systems (DBMS) & SQL (15 Questions)

1. **What is the primary operational difference between `TRUNCATE` and `DELETE` in a PostgreSQL database?**
   - A) `TRUNCATE` is a DML command that fires triggers, while `DELETE` is DDL.
   - B) `TRUNCATE` is a DDL command that deallocates data pages without logging individual row deletions, making it much faster and unfilterable by `WHERE`.
   - C) `DELETE` removes the entire table schema from the catalog.
   - D) There is no functional difference.
   - *Correct Answer*: **B**

2. **In an automotive MES database, which SQL window function assigns consecutive ranks without skipping numbers when values tie?**
   - A) `RANK()`
   - B) `ROW_NUMBER()`
   - C) `DENSE_RANK()`
   - D) `PERCENT_RANK()`
   - *Correct Answer*: **C**

3. **What does the ACID acronym stand for in relational transaction processing?**
   - A) Availability, Consistency, Isolation, Durability
   - B) Atomicity, Consistency, Isolation, Durability
   - C) Authentication, Concurrency, Integrity, Determinism
   - D) Atomicity, Concurrency, Indexing, Decoupling
   - *Correct Answer*: **B**

4. **When joining an orders table with a machine telemetry table, what happens in a `LEFT OUTER JOIN` if a machine has zero telemetry events?**
   - A) The machine row is omitted from the result.
   - B) The machine row is included with `NULL` for all telemetry columns.
   - C) The query throws a foreign key constraint violation.
   - D) The query defaults telemetry values to zero.
   - *Correct Answer*: **B**

5. **Which normal form eliminates partial functional dependencies on a composite primary key?**
   - A) First Normal Form (1NF)
   - B) Second Normal Form (2NF)
   - C) Third Normal Form (3NF)
   - D) Boyce-Codd Normal Form (BCNF)
   - *Correct Answer*: **B**

*(Questions 6 to 15 span Clustered vs Non-clustered Indexes, Query Execution Plans, Foreign Key CASCADE, and Transaction Isolation Levels).*

---

### 2. Python & Algorithmic Logic (15 Questions)

16. **In Python, what is the time complexity of checking membership (`x in collection`) for a `list` vs a `set` containing $N$ elements?**
    - A) $O(1)$ for list, $O(N)$ for set
    - B) $O(N)$ for list, $O(1)$ on average for set
    - C) $O(\log N)$ for list, $O(1)$ for set
    - D) $O(N)$ for both
    - *Correct Answer*: **B**

17. **What is the effect of the `@property` decorator in Python?**
    - A) It makes a method static.
    - B) It allows a method to be accessed like an attribute while enabling getter/setter encapsulation.
    - C) It compiles the Python bytecode into C for high performance.
    - D) It prevents inheritance of the decorated method.
    - *Correct Answer*: **B**

18. **What will be the output of `[x**2 for x in range(5) if x % 2 != 0]`?**
    - A) `[0, 4, 16]`
    - B) `[1, 9]`
    - C) `[1, 4, 9]`
    - D) `[0, 1, 4, 9, 16]`
    - *Correct Answer*: **B**

19. **What is the Global Interpreter Lock (GIL) in CPython?**
    - A) A lock that prevents multiple Python processes from sharing memory.
    - B) A mutex that allows only one native thread to execute Python bytecode at a time.
    - C) A security module preventing unauthorized code injection.
    - D) A database locking mechanism.
    - *Correct Answer*: **B**

20. **Which built-in Python module is best suited for high-performance FIFO queues across threads?**
    - A) `collections.deque` / `queue.Queue`
    - B) `array`
    - C) `list`
    - D) `heapq`
    - *Correct Answer*: **A**

*(Questions 21 to 30 span Generator functions (`yield`), `*args/**kwargs`, Shallow vs Deep Copy, NumPy vectorization, and Lambda expressions).*

---

### 3. Software Engineering, Testing & Industry 4.0 (20 Questions)

31. **In the ANSI/ISA-95 manufacturing architecture, which level is specifically responsible for Manufacturing Operations Management (MES)?**
    - A) Level 1
    - B) Level 2
    - C) Level 3
    - D) Level 4
    - *Correct Answer*: **C**

32. **What does OEE stand for in Lean Manufacturing?**
    - A) Optimal Equipment Energy
    - B) Overall Equipment Effectiveness
    - C) Operational Enterprise Efficiency
    - D) Order Execution Evaluation
    - *Correct Answer*: **B**

33. **Which industrial protocol utilizes a lightweight Publish-Subscribe broker architecture ideal for bandwidth-constrained IoT telemetry?**
    - A) Modbus RTU
    - B) OPC-DA
    - C) MQTT
    - D) Profibus
    - *Correct Answer*: **C**

34. **In the V-Model of software development, what level of testing directly corresponds to the Software Architectural Design?**
    - A) Unit Testing
    - B) Integration Testing
    - C) Acceptance Testing
    - D) Stress Testing
    - *Correct Answer*: **B**

35. **What is the mathematical definition of MTBF (Mean Time Between Failures)?**
    - A) Total Downtime / Number of Breakdowns
    - B) Total Operating Time / Number of Failures
    - C) Planned Time / Scrap Units
    - D) Total Cycle Time / Standard Cycle Time
    - *Correct Answer*: **B**

36. **In an automotive assembly plant, what is "Marriage"?**
    - A) Merging the EBOM and MBOM in the PLM system.
    - B) The physical bolting of the assembled powertrain/chassis to the painted vehicle body.
    - C) The contract signing between the OEM and Tier-1 supplier.
    - D) The connection of the vehicle battery to the cloud.
    - *Correct Answer*: **B**

37. **What is a "Poka-Yoke" system?**
    - A) An inventory replenishment system based on Kanban cards.
    - B) A mistake-proofing mechanism that physically or digitally prevents human error.
    - C) A statistical method for calculating process capability ($C_p$).
    - D) A robotic welding tool calibration routine.
    - *Correct Answer*: **B**

38. **Under ASPICE, what is bidirectional traceability?**
    - A) The ability to run code backwards in a debugger.
    - B) The documented two-way link from requirements through architecture, code, and test cases.
    - C) Two-way communication between the CAN bus and the cloud.
    - D) Tracking parts from customer scrap back to raw mining.
    - *Correct Answer*: **B**

39. **What does the EU Battery Passport mandate by 2027?**
    - A) All electric cars must be manufactured inside the European Union.
    - B) Every EV battery above 2 kWh must carry an accessible digital record of its carbon footprint, recycled content, and supply chain origin.
    - C) Batteries cannot be exported outside Germany.
    - D) Battery charging must be free across Europe.
    - *Correct Answer*: **B**

40. **In Git version control, which command incorporates changes from a feature branch into the current branch by rewriting commit history into a linear sequence?**
    - A) `git merge`
    - B) `git rebase`
    - C) `git cherry-pick`
    - D) `git fetch`
    - *Correct Answer*: **B**

*(Questions 41 to 50 span Equivalence Partitioning, Takt Time calculation, SCADA vs MES roles, 8D Problem Solving, and CI/CD automated gates).*
