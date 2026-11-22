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
   - *Explanation*: `TRUNCATE` quickly empties a table by deallocating pages at the engine level without row-by-row transaction log overhead, whereas `DELETE` is a DML statement that logs each row deletion and executes deletion triggers.

2. **In an automotive MES database, which SQL window function assigns consecutive ranks without skipping numbers when values tie?**
   - A) `RANK()`
   - B) `ROW_NUMBER()`
   - C) `DENSE_RANK()`
   - D) `PERCENT_RANK()`
   - *Correct Answer*: **C**
   - *Explanation*: `DENSE_RANK()` assigns identical ranks to tied rows and assigns the immediate next integer to the subsequent row (e.g., 1, 2, 2, 3), unlike `RANK()` which leaves gaps (e.g., 1, 2, 2, 4).

3. **What does the ACID acronym stand for in relational transaction processing?**
   - A) Availability, Consistency, Isolation, Durability
   - B) Atomicity, Consistency, Isolation, Durability
   - C) Authentication, Concurrency, Integrity, Determinism
   - D) Atomicity, Concurrency, Indexing, Decoupling
   - *Correct Answer*: **B**
   - *Explanation*: ACID guarantees Atomicity (all-or-nothing), Consistency (preserves schema constraints), Isolation (concurrent execution does not leak intermediate states), and Durability (committed data survives crashes).

4. **When joining an orders table with a machine telemetry table, what happens in a `LEFT OUTER JOIN` if a machine has zero telemetry events?**
   - A) The machine row is omitted from the result.
   - B) The machine row is included with `NULL` for all telemetry columns.
   - C) The query throws a foreign key constraint violation.
   - D) The query defaults telemetry values to zero.
   - *Correct Answer*: **B**
   - *Explanation*: A `LEFT OUTER JOIN` preserves all records from the left table; unmatched records from the right table produce `NULL` values.

5. **Which normal form eliminates partial functional dependencies on a composite primary key?**
   - A) First Normal Form (1NF)
   - B) Second Normal Form (2NF)
   - C) Third Normal Form (3NF)
   - D) Boyce-Codd Normal Form (BCNF)
   - *Correct Answer*: **B**
   - *Explanation*: 2NF requires 1NF compliance and mandates that every non-key attribute must depend on the entirety of the primary key, eliminating partial dependencies.

6. **What is the difference between a Clustered Index and a Non-Clustered Index?**
   - A) A clustered index stores pointers to rows; a non-clustered index physically reorders table rows on disk.
   - B) A clustered index determines the physical storage order of rows on disk (only one allowed per table); a non-clustered index is a separate B-tree structure pointing to row locators.
   - C) A clustered index can only be created on character columns.
   - D) Clustered indexes do not support range scans.
   - *Correct Answer*: **B**
   - *Explanation*: Because rows can only be physically sorted in one order on storage, a table can possess only one clustered index. Non-clustered indexes create auxiliary search B-trees containing index keys and pointers to the data rows.

7. **In PostgreSQL, which command analyzes query cost and execution pathways without actually executing the query?**
   - A) `EXECUTE QUERY`
   - B) `SHOW PLAN`
   - C) `EXPLAIN`
   - D) `DESCRIBE EXECUTION`
   - *Correct Answer*: **C**
   - *Explanation*: `EXPLAIN` displays the query planner's execution tree (Seq Scan, Index Scan, Hash Join, estimated cost and rows) without running the statement. `EXPLAIN ANALYZE` actually executes the query to return real runtime metrics.

8. **What is the effect of `ON DELETE CASCADE` on a foreign key relationship?**
   - A) It prevents the deletion of a parent record if child records exist.
   - B) It automatically deletes corresponding child rows when a referenced parent row is deleted.
   - C) It sets the child foreign key values to NULL.
   - D) It triggers an alert in the database server error log.
   - *Correct Answer*: **B**
   - *Explanation*: `ON DELETE CASCADE` ensures referential integrity by automatically propagating the deletion of a parent entity (e.g., Production Order) to all dependent child records (e.g., Order Operations).

9. **Which transaction isolation level completely prevents Dirty Reads, Non-Repeatable Reads, and Phantom Reads?**
   - A) Read Committed
   - B) Read Uncommitted
   - C) Repeatable Read
   - D) Serializable
   - *Correct Answer*: **D**
   - *Explanation*: `Serializable` is the strictest ANSI SQL isolation level, executing concurrent transactions such that the final database state is identical to serial (one-by-one) execution, preventing all concurrency anomalies.

10. **What is a "Covering Index" in SQL query optimization?**
    - A) An index that covers every table in the database schema.
    - B) An index that contains all the columns referenced in a query (`SELECT`, `WHERE`, `JOIN`, `ORDER BY`), allowing the engine to satisfy the query entirely from the index tree without table lookups.
    - C) An encrypted index protecting sensitive columns.
    - D) An index that automatically indexes all text columns.
    - *Correct Answer*: **B**
    - *Explanation*: A covering index satisfies an Index-Only Scan, eliminating expensive table data page reads (heap fetches) and drastically improving query latency.

11. **Which clause is used in SQL to filter rows *after* aggregation has occurred?**
    - A) `WHERE`
    - B) `HAVING`
    - C) `QUALIFY`
    - D) `GROUP BY`
    - *Correct Answer*: **B**
    - *Explanation*: `WHERE` filters rows prior to grouping and aggregation; `HAVING` filters group-level summary records after the aggregation functions evaluate.

12. **In an industrial telemetry schema, what is the advantage of using a composite primary key `(machine_id, recorded_at)`?**
    - A) It guarantees that a single machine cannot have multiple readings with the exact same timestamp while naturally clustering data for fast time-range lookups by machine.
    - B) It reduces the database storage size to zero.
    - C) It allows `NULL` values in the timestamp column.
    - D) It eliminates the need for foreign keys.
    - *Correct Answer*: **A**
    - *Explanation*: A composite primary key enforces uniqueness across the machine and time dimension, while providing clustered physical ordering ideal for queries like "Give me all telemetry for Machine 4 between 08:00 and 16:00".

13. **What is the difference between `UNION` and `UNION ALL`?**
    - A) `UNION` preserves duplicate rows; `UNION ALL` eliminates duplicates.
    - B) `UNION` executes a distinct sorting pass to eliminate duplicate rows, making it slower; `UNION ALL` simply concatenates result sets without deduplication, making it faster.
    - C) `UNION ALL` can only combine tables with identical primary keys.
    - D) There is no functional difference.
    - *Correct Answer*: **B**
    - *Explanation*: `UNION` performs a sort and deduplication pass across combined records; `UNION ALL` appends datasets directly, saving significant memory and CPU cycles when records are known to be distinct.

14. **What does the SQL statement `SELECT COALESCE(scrap_count, 0) FROM production_logs;` do?**
    - A) It deletes rows where `scrap_count` is 0.
    - B) It returns 0 if `scrap_count` is `NULL`; otherwise, it returns the value of `scrap_count`.
    - C) It counts the number of null values.
    - D) It throws a database warning.
    - *Correct Answer*: **B**
    - *Explanation*: `COALESCE` returns the first non-null argument in its parameter list, preventing `NULL` propagation in arithmetic formulas.

15. **Which SQL window function returns the value from the preceding row within the defined partition?**
    - A) `LEAD()`
    - B) `LAG()`
    - C) `FIRST_VALUE()`
    - D) `NTH_VALUE()`
    - *Correct Answer*: **B**
    - *Explanation*: `LAG(column, offset)` accesses data from a previous row within the partition without requiring a self-join, ideal for calculating delta cycle times or sensor value changes.

---

### 2. Python & Algorithmic Logic (15 Questions)

16. **In Python, what is the time complexity of checking membership (`x in collection`) for a `list` vs a `set` containing $N$ elements?**
    - A) $O(1)$ for list, $O(N)$ for set
    - B) $O(N)$ for list, $O(1)$ on average for set
    - C) $O(\log N)$ for list, $O(1)$ for set
    - D) $O(N)$ for both
    - *Correct Answer*: **B**
    - *Explanation*: Python lists execute linear search $O(N)$, whereas Python sets are implemented as hash tables offering average $O(1)$ lookup time.

17. **What is the effect of the `@property` decorator in Python?**
    - A) It makes a method static.
    - B) It allows a method to be accessed like an attribute while enabling getter/setter encapsulation.
    - C) It compiles the Python bytecode into C for high performance.
    - D) It prevents inheritance of the decorated method.
    - *Correct Answer*: **B**
    - *Explanation*: `@property` turns an instance method into a getter attribute, allowing programmatic validation and data transformation behind standard dot syntax.

18. **What will be the output of `[x**2 for x in range(5) if x % 2 != 0]`?**
    - A) `[0, 4, 16]`
    - B) `[1, 9]`
    - C) `[1, 4, 9]`
    - D) `[0, 1, 4, 9, 16]`
    - *Correct Answer*: **B**
    - *Explanation*: `range(5)` evaluates numbers 0, 1, 2, 3, 4. The odd numbers are 1 and 3. Their squares are $1^2 = 1$ and $3^2 = 9$.

19. **What is the Global Interpreter Lock (GIL) in CPython?**
    - A) A lock that prevents multiple Python processes from sharing memory.
    - B) A mutex that allows only one native thread to execute Python bytecode at a time.
    - C) A security module preventing unauthorized code injection.
    - D) A database locking mechanism.
    - *Correct Answer*: **B**
    - *Explanation*: The GIL prevents race conditions in CPython's reference-counting memory management by ensuring only one thread executes Python bytecode at any instant.

20. **Which built-in Python module is best suited for high-performance FIFO queues across threads?**
    - A) `collections.deque` / `queue.Queue`
    - B) `array`
    - C) `list`
    - D) `heapq`
    - *Correct Answer*: **A**
    - *Explanation*: `collections.deque` provides $O(1)$ appends and pops from both ends, and `queue.Queue` provides thread-safe locking mechanisms, unlike lists which have $O(N)$ pops from index 0.

21. **What is the primary operational difference between `shallow copy` and `deep copy` in Python?**
    - A) Shallow copy copies only strings; deep copy copies numbers.
    - B) Shallow copy constructs a new compound object and inserts references to the original child objects; deep copy recursively copies all nested objects.
    - C) Deep copy creates read-only variables.
    - D) There is no difference in Python 3.
    - *Correct Answer*: **B**
    - *Explanation*: With `copy.copy()`, modifying a nested list inside the copied structure alters the original. `copy.deepcopy()` creates completely independent recursive clones.

22. **What does the `yield` keyword do in a Python function?**
    - A) It terminates the program execution immediately.
    - B) It turns the function into a generator, producing values lazily on demand while pausing its state between iterations.
    - C) It catches unhandled exceptions.
    - D) It imports external C libraries.
    - *Correct Answer*: **B**
    - *Explanation*: `yield` preserves the local execution frame and variable state of a function, generating elements one at a time for memory-efficient iteration over massive data streams.

23. **What is the purpose of `*args` and `**kwargs` in a Python function signature?**
    - A) They enforce strong type checking.
    - B) `*args` passes a variable number of positional arguments as a tuple; `**kwargs` passes a variable number of keyword arguments as a dictionary.
    - C) They allocate memory on the GPU.
    - D) They restrict function access to admin users.
    - *Correct Answer*: **B**
    - *Explanation*: `*args` collects arbitrary positional arguments into a tuple, while `**kwargs` collects arbitrary keyword arguments into a dictionary.

24. **In NumPy, what is "broadcasting"?**
    - A) Transmitting array data over local network sockets.
    - B) The arithmetic mechanism allowing NumPy to treat arrays of different shapes during element-wise mathematical operations without making unnecessary copies in memory.
    - C) Printing array elements to stdout.
    - D) Converting floating point numbers to integers.
    - *Correct Answer*: **B**
    - *Explanation*: Broadcasting allows element-wise operations between arrays of differing dimensions (e.g., adding a $1 \times N$ vector to an $M \times N$ matrix) by conceptually stretching trailing dimensions according to compatible dimension rules.

25. **What is the time complexity of searching for an element in a balanced Binary Search Tree (BST) containing $N$ nodes?**
    - A) $O(1)$
    - B) $O(N)$
    - C) $O(\log N)$
    - D) $O(N^2)$
    - *Correct Answer*: **C**
    - *Explanation*: Each comparison in a balanced BST halves the remaining search space, yielding logarithmic $O(\log N)$ search complexity.

26. **Which Python statement handles cleanup tasks (like closing files or database connections) regardless of whether an exception occurred?**
    - A) `catch`
    - B) `finally`
    - C) `else`
    - D) `defer`
    - *Correct Answer*: **B**
    - *Explanation*: The `finally` block in a `try...except...finally` construct executes unconditionally, ensuring critical resource deallocation.

27. **What is the difference between `==` and `is` in Python?**
    - A) `==` checks value equality; `is` checks reference/object identity in memory (`id(a) == id(b)`).
    - B) `==` checks identity; `is` checks value equality.
    - C) They are identical in Python 3.
    - D) `is` is only used for numerical values.
    - *Correct Answer*: **A**
    - *Explanation*: `==` evaluates the equality operator (`__eq__`), while `is` verifies whether both variables point to the exact same memory address.

28. **In Pandas, which method is most computationally efficient for calculating rolling averages over a 1-million-row sensor dataframe?**
    - A) Writing a Python `for` loop over `df.iterrows()`.
    - B) Using the vectorized `df['sensor'].rolling(window=50).mean()`.
    - C) Using list comprehensions with `df.iloc[]`.
    - D) Converting the dataframe to a dictionary and iterating keys.
    - *Correct Answer*: **B**
    - *Explanation*: Built-in Pandas/NumPy window operations execute in pre-compiled C/Cython vector loops, operating orders of magnitude faster than Python-level iteration.

29. **What does a Python Lambda function represent?**
    - A) A continuous background service thread.
    - B) An anonymous, small inline function defined with the `lambda` keyword that evaluates a single expression.
    - C) A mathematical solver for differential equations.
    - D) A decorator for class constructors.
    - *Correct Answer*: **B**
    - *Explanation*: Lambdas are syntactic sugar for single-expression anonymous functions, commonly passed as arguments to higher-order functions like `map()`, `filter()`, or `sorted(key=...)`.

30. **Which sorting algorithm has a worst-case time complexity of $O(N \log N)$ and is stable?**
    - A) QuickSort
    - B) MergeSort
    - C) SelectionSort
    - D) BubbleSort
    - *Correct Answer*: **B**
    - *Explanation*: MergeSort guarantees $O(N \log N)$ in best, average, and worst cases while preserving the relative order of tied elements (stable). (QuickSort degrades to $O(N^2)$ worst case).

---

### 3. Software Engineering, Testing & Industry 4.0 (20 Questions)

31. **In the ANSI/ISA-95 manufacturing architecture, which level is specifically responsible for Manufacturing Operations Management (MES)?**
    - A) Level 1
    - B) Level 2
    - C) Level 3
    - D) Level 4
    - *Correct Answer*: **C**
    - *Explanation*: ISA-95 designates Level 3 as Manufacturing Operations Management (MES/MOM), governing dispatching, execution, production tracking, genealogy, and quality.

32. **What does OEE stand for in Lean Manufacturing?**
    - A) Optimal Equipment Energy
    - B) Overall Equipment Effectiveness
    - C) Operational Enterprise Efficiency
    - D) Order Execution Evaluation
    - *Correct Answer*: **B**
    - *Explanation*: OEE measures manufacturing productivity: $\text{OEE} = \text{Availability} \times \text{Performance} \times \text{Quality}$.

33. **Which industrial protocol utilizes a lightweight Publish-Subscribe broker architecture ideal for bandwidth-constrained IoT telemetry?**
    - A) Modbus RTU
    - B) OPC-DA
    - C) MQTT
    - D) Profibus
    - *Correct Answer*: **C**
    - *Explanation*: MQTT (Message Queuing Telemetry Transport) uses a lightweight pub/sub model with minimal 2-byte header overhead, perfect for high-frequency edge telemetry.

34. **In the V-Model of software development, what level of testing directly corresponds to the Software Architectural Design?**
    - A) Unit Testing
    - B) Integration Testing
    - C) Acceptance Testing
    - D) Stress Testing
    - *Correct Answer*: **B**
    - *Explanation*: In the V-Model, Integration Testing verifies that software components and subsystems interact properly according to the Software Architectural Design.

35. **What is the mathematical definition of MTBF (Mean Time Between Failures)?**
    - A) Total Downtime / Number of Breakdowns
    - B) Total Operating Time / Number of Failures
    - C) Planned Time / Scrap Units
    - D) Total Cycle Time / Standard Cycle Time
    - *Correct Answer*: **B**
    - *Explanation*: $\text{MTBF} = \frac{\text{Total Operating Time (Uptime)}}{\text{Number of Failures}}$. It measures the reliability of repairable equipment.

36. **In an automotive assembly plant, what is "Marriage"?**
    - A) Merging the EBOM and MBOM in the PLM system.
    - B) The physical bolting of the assembled powertrain/chassis to the painted vehicle body.
    - C) The contract signing between the OEM and Tier-1 supplier.
    - D) The connection of the vehicle battery to the cloud.
    - *Correct Answer*: **B**
    - *Explanation*: Marriage is the pivotal assembly workstation where the pre-assembled mechanical chassis/powertrain is joined to the painted vehicle body.

37. **What is a "Poka-Yoke" system?**
    - A) An inventory replenishment system based on Kanban cards.
    - B) A mistake-proofing mechanism that physically or digitally prevents human error.
    - C) A statistical method for calculating process capability ($C_p$).
    - D) A robotic welding tool calibration routine.
    - *Correct Answer*: **B**
    - *Explanation*: Poka-Yoke (mistake-proofing) utilizes physical or digital interlocks to make human errors impossible or immediately detectable.

38. **Under ASPICE, what is bidirectional traceability?**
    - A) The ability to run code backwards in a debugger.
    - B) The documented two-way link from customer requirements through architecture, code, and test cases.
    - C) Two-way communication between the CAN bus and the cloud.
    - D) Tracking parts from customer scrap back to raw mining.
    - *Correct Answer*: **B**
    - *Explanation*: Bidirectional traceability ensures every requirement traces forward to design, implementation, and test cases, and every test case traces backward to its originating requirement.

39. **What does the EU Battery Passport mandate by 2027?**
    - A) All electric cars must be manufactured inside the European Union.
    - B) Every EV battery above 2 kWh must carry an accessible digital record of its carbon footprint, recycled content, and supply chain origin.
    - C) Batteries cannot be exported outside Germany.
    - D) Battery charging must be free across Europe.
    - *Correct Answer*: **B**
    - *Explanation*: The EU Battery Regulation (EU 2023/1542) mandates digital product passports containing verified data on carbon footprint, recycled materials, and supply chain origin for batteries $> 2 \text{ kWh}$.

40. **In Git version control, which command incorporates changes from a feature branch into the current branch by rewriting commit history into a linear sequence?**
    - A) `git merge`
    - B) `git rebase`
    - C) `git cherry-pick`
    - D) `git fetch`
    - *Correct Answer*: **B**
    - *Explanation*: `git rebase` replays commits from the current branch onto the tip of another branch, authoring a clean linear commit history without merge commits.

41. **In black-box software testing, what is "Equivalence Partitioning"?**
    - A) Splitting database tables into equal partitions.
    - B) Dividing the input domain of software into classes of data from which test cases can be derived, assuming all values in a partition behave identically.
    - C) Measuring CPU load balance across servers.
    - D) Dividing code reviews equally among team members.
    - *Correct Answer*: **B**
    - *Explanation*: Equivalence partitioning groups valid and invalid inputs into classes, selecting representative test values from each class to maximize test coverage while minimizing test case volume.

42. **What is Boundary Value Analysis (BVA)?**
    - A) Testing system behavior at the edges/extremes of input equivalence partitions (e.g., min, min+1, nominal, max-1, max).
    - B) Checking network router bandwidth thresholds.
    - C) Measuring memory heap limits.
    - D) Profiling database table size boundaries.
    - *Correct Answer*: **A**
    - *Explanation*: Defects cluster disproportionately at input boundaries; BVA tests extreme edge conditions where off-by-one errors frequently occur.

43. **What is the key role of an Edge Industrial PC (IPC) compared to a central cloud server?**
    - A) The IPC provides cheaper storage than AWS.
    - B) The IPC executes low-latency local processing, protocol translation, and deterministic machine interlocks right at the machine level, operating even when cloud WAN fails.
    - C) The IPC completely replaces corporate ERP systems.
    - D) IPCs do not require operating systems.
    - *Correct Answer*: **B**
    - *Explanation*: Edge IPCs operate in close proximity to physical assets, delivering sub-second response times, filtering noise, and maintaining local operational continuity during network disconnections.

44. **In continuous integration (CI), what is the role of an automated build pipeline?**
    - A) Automatically writing production code without human input.
    - B) Automatically compiling code, running automated unit/integration tests, and executing static analysis whenever new commits are pushed.
    - C) Generating employee performance appraisals.
    - D) Managing physical warehouse shipping logistics.
    - *Correct Answer*: **B**
    - *Explanation*: CI pipelines validate code health automatically upon every commit, catching integration errors, regressions, and syntax defects early.

45. **What is regression testing?**
    - A) Testing software on obsolete 1990s hardware.
    - B) Re-running functional and non-functional tests to ensure that previously developed and tested software still performs correctly after code modifications.
    - C) Testing mathematical regression curves.
    - D) Testing software when developers resign.
    - *Correct Answer*: **B**
    - *Explanation*: Regression testing ensures that bug fixes, security patches, or new feature additions have not inadvertently broken existing working system functionality.

46. **What is the difference between Verification and Validation?**
    - A) Verification asks "Are we building the product right?"; Validation asks "Are we building the right product?".
    - B) Verification is done by customers; Validation is done by developers.
    - C) Verification applies to hardware; Validation applies to software.
    - D) There is no distinction in modern software engineering.
    - *Correct Answer*: **A**
    - *Explanation*: Verification evaluates work products against specified requirements during design and coding; Validation evaluates the completed software to ensure it satisfies actual operational and user needs.

47. **What is a "Digital Twin" in Industry 4.0?**
    - A) A backup database server running on standby.
    - B) A virtual, computational representation of a physical asset, process, or system that mirrors its real-world behavior using real-time sensor telemetry and simulation.
    - C) Having two identical manufacturing assembly lines.
    - D) Printing a 3D scale model of a car body.
    - *Correct Answer*: **B**
    - *Explanation*: A digital twin couples physical telemetry with physics-based and data-driven computational models to simulate, predict, and optimize machine operations in real time.

48. **In automotive functional safety (ISO 26262), what is the highest risk integrity level?**
    - A) ASIL A
    - B) ASIL B
    - C) ASIL C
    - D) ASIL D
    - *Correct Answer*: **D**
    - *Explanation*: ASIL D represents the most severe automotive safety integrity level, requiring the most rigorous architectural redundancies, independent reviews, and fault-tolerant designs.

49. **What does "Backflushing" mean in ERP/MES manufacturing execution?**
    - A) Cleaning coolant pipes with high-pressure fluid.
    - B) Automatically issuing and deducting component inventory based on finished goods production confirmations without scanning individual component barcodes.
    - C) Rolling back database transactions.
    - D) Reversing vehicle assembly sequence.
    - *Correct Answer*: **B**
    - *Explanation*: Backflushing automates material consumption accounting by multiplying the confirmed quantity of finished products by the standard MBOM component quantities.

50. **What is the primary objective of an 8D Problem Solving process?**
    - A) Firing the operator responsible for the mistake.
    - B) Identifying root causes, implementing immediate containment, verifying permanent corrective actions, and updating engineering documentation to prevent recurrence.
    - C) Increasing the speed of the assembly line by 8%.
    - D) Calculating the 8 financial ratios of the plant.
    - *Correct Answer*: **B**
    - *Explanation*: The 8D methodology is a disciplined, team-oriented problem-solving framework focused on root cause analysis, containment, permanent corrective action, and systemic recurrence prevention.
