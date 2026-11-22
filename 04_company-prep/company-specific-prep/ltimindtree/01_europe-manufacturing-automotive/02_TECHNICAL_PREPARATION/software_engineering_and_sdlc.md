# Software Engineering, SDLC & Automotive Process Frameworks

## Waterfall, Agile Scrum, the V-Model (ASPICE) & CI/CD Pipelines



---



### 1. Software Development Lifecycle (SDLC) Paradigms



In modern IT consulting for industrial enterprises, candidates must master the contrast between traditional linear delivery models, agile iterative delivery, and specialized automotive safety-critical processes.



```

+---------------------------------------------------------------------------------------------------+

|                                  SDLC MODELS: A STRATEGIC COMPARISON                               |

+----------------------+------------------------------------+---------------------------------------+

| Dimension            | Traditional Waterfall              | Agile / Scrum                         |

+----------------------+------------------------------------+---------------------------------------+

| Requirement Changes  | Rigid; costly change request phase | Welcomed; prioritized in Product B/log|

| Delivery Cadence     | Big-Bang at end of project         | Working software every 2 to 3 weeks   |

| Customer Involvement | At start (Reqs) and end (UAT)      | Continuous (Sprint Review/Demo)       |

| Risk Profile         | High risk of late divergence       | Low risk; early failure and adaptation|

| Documentation        | Heavy, formal contracts            | Working software over documentation   |

| Automotive Fit       | Plant civil construction / tooling | Cloud analytics, MES dashboards, apps |

+----------------------+------------------------------------+---------------------------------------+

```



---



### 2. The V-Model in Automotive Systems & ASPICE



While pure IT applications utilize Agile, safety-critical embedded systems and manufacturing control systems adhere to the **V-Model**, codified in the automotive sector through **Automotive SPICE (ASPICE)**.



```

+---------------------------------------------------------------------------------------------------+

|                                 THE AUTOMOTIVE ASPICE V-MODEL                                     |

+---------------------------------------------------------------------------------------------------+

|  [SYS.1 / SYS.2]                                                           [SYS.5]                |

|  Stakeholder Requirements  =============================================>  System Acceptance Test |

|           \                                                                    ^                  |

|            v                                                                  /                   |

|         [SYS.3]                                                            [SYS.4]                |

|         System Architectural Design ====================================>  System Integration Test|

|                  \                                                              ^                 |

|                   v                                                            /                  |

|                [SWE.1 / SWE.2]                                              [SWE.6]               |

|                Software Requirements ====================================>  Software Qualification|

|                         \                                                        ^                |

|                          v                                                      /                 |

|                       [SWE.3]                                                [SWE.5]              |

|                       Software Architecture & Design ======================> Software Integration |

|                                \                                                  ^               |

|                                 v                                                /                |

|                              [SWE.4]                                          [SWE.4]             |

|                              Unit Implementation / Coding ==================> Unit Testing        |

+---------------------------------------------------------------------------------------------------+

```



#### The Golden Rule: Bidirectional Traceability

In an ASPICE audit, an engineer must demonstrate:

1. **Forward Traceability**: For every customer requirement $R_i$, there exists an architectural block $A_i$, source code implementation $C_i$, and verified test case $T_i$.

2. **Backward Traceability**: For every line of code $C_j$ and test case $T_j$, there is a documented requirement justifying its existence. No "orphan code" is permitted.



---



### 3. Agile Ceremonies, Roles & Artifacts in Industrial IT



LTIMindtree executes its global manufacturing engagements using scaled Agile (Scrum / SAFe):



#### A. Key Roles

- **Product Owner (PO)**: Represents client manufacturing stakeholders (e.g., Plant Operations Director, Quality Manager); owns the Product Backlog.

- **Scrum Master (SM)**: Facilitates ceremonies, clears delivery blockers, shields developers from external noise.

- **Development Team**: Cross-functional team (Solution Architect, Data Engineer, MES Specialist, QA Tester).



#### B. The 4 Scrum Ceremonies

1. **Sprint Planning (Start of Sprint, typically 2 weeks)**: Team breaks user stories into technical tasks, estimates effort using Planning Poker (Story Points via Fibonacci: 1, 2, 3, 5, 8, 13), and commits to Sprint Backlog.

2. **Daily Standup (15 minutes)**: Every member answers 3 questions:

   - What did I accomplish yesterday?

   - What will I accomplish today?

   - What blockers / impediments are in my way?

3. **Sprint Review / Demo (End of Sprint)**: Working demonstration of new features (e.g., live OEE dashboard or MES barcode scanner interface) presented to client stakeholders for formal feedback.

4. **Sprint Retrospective**: Internal team discussion on process optimization: What went well? What went poorly? What concrete actions will we take next sprint?



---



### 4. Authoring Professional User Stories & Acceptance Criteria



Consulting domain trainees are frequently required to draft User Stories for enterprise developers. A professional story follows the **Connextra template**:



```gherkin

Title: US-104: Real-time Robotic Torque Data Ingestion & Poka-Yoke Interlock



As an Assembly Line Station Operator at the Chassis Marriage Station,

I want the MES system to automatically capture bolt torque readings from the Atlas Copco nutrunner,

So that the conveyor automatically interlocks and prevents the vehicle from advancing if any sub-frame bolt fails to achieve the specified 75 ± 3 Nm torque.



Acceptance Criteria (GIVEN-WHEN-THEN / Cucumber Gherkin):

Scenario 1: Torque measurement within specification

  Given the vehicle chassis is locked in Station 30

  When the operator completes tightening bolt #4 and the tool logs 76.2 Nm

  Then the MES station UI indicator shall turn GREEN

  And the torque value and timestamp shall be appended to the VIN genealogy database

  And the carrier interlock shall release when all 4 bolts are confirmed.



Scenario 2: Torque measurement out of tolerance (Under-torque)

  Given the vehicle chassis is locked in Station 30

  When the operator tightens bolt #2 and the tool logs 68.5 Nm

  Then the MES station UI indicator shall flash RED

  And an audible warning alarm shall sound

  And the conveyor drive PLC shall remain electronically locked

  And a defect rework ticket shall be generated automatically in the shop-floor queue.

```

