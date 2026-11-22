# Responsibility-to-Competency Mapping Matrix [PREPARATION INFERENCE]

## Deconstructing Practice Competency Focus into Measurable Interview Dimensions



---



### Matrix Overview & Evidentiary Provenance [PREPARATION INFERENCE]

> **Evidentiary Note**: The operational responsibilities mapped below represent specialized consulting practice focus areas **[PREPARATION INFERENCE]** curated for the Europe Manufacturing practice, rather than verbatim text from the initial IIT Kanpur general campus placement proforma **[PROFORMA]**. This mapping provides an actionable preparation framework connecting academic HWRE modeling to enterprise smart factory competencies.

The following matrix provides an operational mapping between key role dimensions in the LTIMindtree Manufacturing (Automotive) practice and the corresponding technical competencies, software toolchains, interview questions, and candidate proof points.



```

+-------------------------------------------------------------------------------------------------------------------------+

|                                  LTIMINDTREE RECRUITMENT COMPETENCY MAP                                                 |

+------------------------------+------------------------------+---------------------------+-------------------------------+

| JD Responsibility            | Core Engineering Competency  | Enterprise Tech Stack     | Candidate Proof Point (HWRE)  |

+------------------------------+------------------------------+---------------------------+-------------------------------+

| 1. Domain Consulting & Req.  | Process flow analysis,       | Visio, Miro, Jira,        | Catchment routing, hydraulic  |

|    Gathering (BIW, Paint, GA)| ISA-95 L0-L4 hierarchy       | Confluence, UML, BPMN 2.0 | process engineering diagrams  |

+------------------------------+------------------------------+---------------------------+-------------------------------+

| 2. Smart Manufacturing / MES | Shop-floor execution,        | Apriso, Siemens Opcenter, | Sensor telemetry logging,     |

|    & PLM-ERP Integration     | EBOM-MBOM reconciliation     | Teamcenter, SAP S/4HANA   | closed-loop system simulation |

+------------------------------+------------------------------+---------------------------+-------------------------------+

| 3. Shop-Floor Telemetry,     | Industrial protocols, edge   | OPC-UA, MQTT, Kafka,      | Hydrological telemetry, flume |

|    IIoT & OEE Analytics      | ingest, time-series metrics  | SQL, Python, Power BI     | sensor calibration, Pandas QA |

+------------------------------+------------------------------+---------------------------+-------------------------------+

| 4. EV Battery & SDV          | Quality traceability,        | 2D DataMatrix, ASPICE,    | Contaminant tracking, spatial |

|    Initiatives               | serialization, OTA pipelines | ISO 26262, JSON/REST      | dispersion, hazard risk curves|

+------------------------------+------------------------------+---------------------------+-------------------------------+

| 5. QA, Testing & SDLC        | Test case authoring, UAT,    | Jira, Bugzilla, Selenium, | Numerical model verification, |

|    Execution (Agile/V-Model) | root-cause analysis (8D/5W)  | PyTest, Postman, Git      | grid sensitivity convergence  |

+------------------------------+------------------------------+---------------------------+-------------------------------+

```



---



### Detailed Decomposition & Interview Battlecards



#### Responsibility 1: Domain Consulting & Business Analysis

- **JD Requirement**: Understand manufacturing landscapes (BIW, Paint Shop, Powertrain, Assembly). Gather and document functional requirements. Map shop-floor workflows to ISA-95.

- **Underlying Engineering Principles**:

  - Discrete manufacturing flow: Stamping -> BIW (Welding) -> Cathodic Dip Painting / Sealing -> Trim, Chassis, Final (TCF) -> End of Line (EOL) Testing.

  - ISA-95 standard: Level 0 (Physical production process) -> Level 1 (Sensing/Actuation) -> Level 2 (PLC/SCADA control) -> Level 3 (MES operations management) -> Level 4 (ERP business logistics).

- **Interview Probing Angles**:

  - *"How does an automotive assembly line differ from a continuous chemical process?"*

  - *"Can you explain the ISA-95 functional hierarchy and what data travels between Level 2 and Level 3?"*

  - *"If a plant manager complains about line starvation at the Chassis marriage station, how would you structure your requirement gathering?"*

- **Candidate Strategy**: Emphasize systems engineering, boundary definitions, process flow charting (BPMN), and translating operational bottlenecks into structured user stories with acceptance criteria.



#### Responsibility 2: Smart Manufacturing & MES/PLM Digital Thread

- **JD Requirement**: Assist in configuring and testing MES platforms (Apriso, Opcenter, FactoryTalk). Support PLM-to-ERP integrations. Ensure BOM transformation.

- **Underlying Engineering Principles**:

  - EBOM (as-designed) to MBOM (as-planned/as-built) reconciliation: Engineering structures parts by functional system (e.g., braking system); Manufacturing structures parts by assembly station order (e.g., brake calipers mounted before brake bleeding).

  - Work Order dispatching, genealogy tracking, tool interlocks (Poka-Yoke).

- **Interview Probing Angles**:

  - *"What is the difference between an EBOM and an MBOM?"*

  - *"Why cannot an ERP like SAP S/4HANA directly manage real-time robot operations on the shop floor?"*

  - *"What is a Digital Thread and why do automotive OEMs invest tens of millions in it?"*

- **Candidate Strategy**: Detail the architectural separation of concerns: ERP plans the month/week, MES dispatches the minute/second, PLM governs the product definition. Relate this to hydraulic control loops where master water releases (ERP) are regulated by local gate controllers (MES/PLC).



#### Responsibility 3: Shop-Floor Telemetry, IIoT & Analytics

- **JD Requirement**: Work with IIoT protocols (OPC-UA, MQTT). Build SQL data validation pipelines, dashboards (Power BI / Excel) for OEE, MTBF, MTTR, scrap rate.

- **Underlying Engineering Principles**:

  - Industrial edge data ingestion: OPC-UA (industrial machine server-client) to MQTT (lightweight pub-sub broker) to cloud data lake.

  - Metric Formulations:

    $$	ext{OEE} = 	ext{Availability} 	imes 	ext{Performance} 	imes 	ext{Quality}$$

    $$	ext{MTBF} = 

rac{	ext{Total Operating Time}}{	ext{Number of Failures}}, \quad 	ext{MTTR} = 

rac{	ext{Total Downtime}}{	ext{Number of Failures}}$$

- **Interview Probing Angles**:

  - *"If a press line has 90% Availability, 85% Performance, and 98% Quality, what is its OEE? Is this acceptable?"*

  - *"How would you write a SQL query to calculate machine downtime using start and stop event timestamps?"*

  - *"Why is MQTT preferred over HTTP for high-frequency shop-floor sensor telemetry?"*

- **Candidate Strategy**: Demonstrate quantitative fluency. Immediately write down the OEE component breakdown ($0.90 	imes 0.85 	imes 0.98 = 74.97\%$). Highlight hands-on Python/Pandas and SQL window functions (`LAG`, `LEAD`, `SUM() OVER()`) used to process hydrological sensor time-series.



#### Responsibility 4: EV Battery & SDV Initiatives

- **JD Requirement**: Support EV battery cell traceability, battery passport, end-of-line testing, and Software-Defined Vehicle validation.

- **Underlying Engineering Principles**:

  - Battery serialization: Cell-to-Module-to-Pack genealogy.

  - End-of-Line electrical testing: Open Circuit Voltage (OCV), Internal Resistance (AC/DC IR), insulation resistance (Hi-Pot).

  - SDV: Decoupling of software lifecycle from physical 7-year vehicle refresh cycles; Over-The-Air (OTA) firmware delta updates.

- **Interview Probing Angles**:

  - *"What are the critical quality inspection checkpoints during lithium-ion battery pack assembly?"*

  - *"What is the EU Battery Passport and how does it affect IT systems architecture?"*

  - *"How does ASPICE guide software development for automotive electronic control units?"*

- **Candidate Strategy**: Explain end-to-end data integrity. Connect battery degradation and thermal runaway risk modeling to computational transport phenomena and finite difference equations.



#### Responsibility 5: QA, Testing & SDLC Execution

- **JD Requirement**: Formulate test plans, author test cases, conduct UAT, track defects in Jira, perform root-cause analysis (8D / 5-Why), work in Agile/V-Model.

- **Underlying Engineering Principles**:

  - Verification & Validation (V-Model): Requirements <-> Acceptance Testing; System Design <-> System Testing; Architecture <-> Integration Testing; Module Design <-> Unit Testing.

  - Defect lifecycle: New -> Assigned -> In Progress -> Resolved -> Retested -> Closed.

  - Root Cause Analysis: 5-Whys and 8 Disciplines (8D) containment.

- **Interview Probing Angles**:

  - *"How do you write a test case for an automated torque tool interlock that must reject bolts outside 45 ± 2 Nm?"*

  - *"What is the difference between Boundary Value Analysis and Equivalence Partitioning?"*

  - *"Walk me through how you resolved a critical bug during an engineering simulation."*

- **Candidate Strategy**: Frame numerical code validation (benchmarking against analytical solutions, grid convergence index, boundary condition stress tests) as rigorous formal QA and testing experience.

