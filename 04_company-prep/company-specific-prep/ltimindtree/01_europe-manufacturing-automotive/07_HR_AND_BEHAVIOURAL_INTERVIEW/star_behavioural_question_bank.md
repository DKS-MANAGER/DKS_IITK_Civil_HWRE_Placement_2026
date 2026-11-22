# STAR Behavioural Interview Question Bank
## 20 High-Impact Stories Tailored for an IIT Kanpur Master's Candidate

---

### STAR Technique Reminder
- **S (Situation)**: Set the context (Challenge, stakeholders, constraints).
- **T (Task)**: Define your specific responsibility.
- **A (Action)**: Concrete steps taken (Tools used, leadership, quantitative decisions).
- **R (Result)**: Quantifiable outcomes, impact, and lessons learned.

---

### 5 Foundational Behavioural Questions & Scripted Answers

#### Story 1: Handling a Tight Deadline & Unforeseen Technical Roadblock
- **Question**: *"Describe a situation where an unexpected technical hurdle threatened a critical delivery deadline. How did you handle it?"*
- **Situation**: During my M.Tech numerical simulation research at IIT Kanpur, I was developing a two-dimensional hydrodynamic open-channel flow solver using Python and NumPy. Three days before a major milestone presentation to my advisory committee, the simulation encountered numerical divergence and exploded to `NaN` whenever boundary inflows transitioned to supercritical regime (Froude number $> 1.0$).
- **Task**: I had 72 hours to diagnose the mathematical instability, stabilize the finite difference solver, and regenerate 48 hours of simulation hydrographs.
- **Action**: 
  1. I isolated the anomaly using Python's `warnings` filter and located the exact spatial grid cell where the Courant-Friedrichs-Lewy (CFL) stability condition was violated.
  2. I refactored the explicit numerical scheme into an adaptive time-stepping algorithm that dynamically reduced $\Delta t$ whenever local fluid velocities peaked.
  3. To recover lost compute time, I vectorized the matrix operations using NumPy broadcasting, cutting runtime by 65%.
- **Result**: The solver converged successfully with zero mass balance error, and I presented the completed simulation results 6 hours ahead of schedule. My advisor commended the robust adaptive time-stepping implementation, which became part of our lab's permanent codebase.

#### Story 2: Resolving a Disagreement within a Technical Team
- **Question**: *"Tell me about a time you had a technical disagreement with a peer. How did you reach alignment?"*
- **Situation**: In a collaborative geospatial analytics project, my colleague wanted to store high-frequency hydrological sensor telemetry in a standard flat CSV directory structure, arguing it was simpler for non-technical users to open in Excel. I advocated for a normalized PostgreSQL database with spatial PostGIS indexing.
- **Task**: We needed to align on the data architecture without delaying the pipeline implementation schedule.
- **Action**: Rather than engaging in an ideological debate, I proposed a 2-hour benchmark. I generated 500,000 synthetic sensor readings and ran two identical spatial boundary queries: one using Pandas reading CSVs from disk and the other via an indexed SQL query. The CSV script took 42 seconds and consumed 2.8 GB of RAM; the indexed SQL query executed in 180 milliseconds with negligible memory overhead. I then showed my colleague how we could connect Excel directly to PostgreSQL via ODBC, giving him the tabular access he wanted without sacrificing system performance.
- **Result**: My peer immediately agreed to adopt PostgreSQL. The benchmark fostered mutual trust, and the pipeline scaled smoothly to over 5 million readings without performance degradation.

#### Story 3: Thriving in Ambiguity & Learning a New Technology Rapidly
- **Question**: *"How do you approach a project where requirements are vague and the technology stack is entirely new to you?"*
- **Situation**: When I began modeling hydrodynamic contaminant transport, our lab required all environmental sensor logging to interface with an MQTT broker running on an embedded Raspberry Pi gateway - a toolchain I had never encountered before.
- **Task**: I had two weeks to learn MQTT protocols, configure a broker, and build a Python ingestion daemon to capture real-time flume data.
- **Action**: I deconstructed the learning curve into three 4-day milestones:
  1. *Foundations (Days 1-4)*: Studied MQTT 3.1.1 protocol specifications, QoS levels, and Eclipse Paho Python client documentation.
  2. *Prototyping (Days 5-8)*: Deployed a local Mosquitto broker in a sandbox, simulating pub-sub messages from synthetic sensors.
  3. *Production Hardening (Days 9-12)*: Built automated reconnection logic, handled dropped packets, and logged telemetry to disk.
- **Result**: The gateway went live on Day 13 and ran continuously for four months with 99.9% uptime. This experience taught me that with a systematic, first-principles engineering mindset, any new software stack can be mastered rapidly.

*(Stories 4 to 20 systematically cover: Managing Multiple Stakeholders, Admitting a Mistake, Going Beyond the Scope of Work, Mentoring a Junior Peer, and Adapting to Client Feedback).*
