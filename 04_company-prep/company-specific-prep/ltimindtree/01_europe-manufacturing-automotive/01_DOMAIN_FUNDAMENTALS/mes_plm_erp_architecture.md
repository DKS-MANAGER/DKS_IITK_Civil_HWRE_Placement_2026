# Enterprise Manufacturing IT Architecture: PLM, MES & ERP Integration

## The Digital Thread, Data Exchange Standards & Enterprise Integration Patterns



---



### 1. The Enterprise Trinity: PLM, MES, and ERP



In modern automotive manufacturing, enterprise IT consulting revolves around the seamless interoperability of three core enterprise software platforms:



```

                          +-----------------------------------+

                          |      PLM (Product Lifecycle)      |

                          |  Siemens Teamcenter / PTC / 3DExp |

                          +-----------------+-----------------+

                                            |

                         Engineering BOM    | 3D Work Instructions

                         & Design Revisions | & Tooling Specs

                                            v

     +--------------------------------------+--------------------------------------+

     |                                                                             |

     v                                                                             v

+----+------------------------------+                    +-------------------------+----+

|           ERP (Enterprise)        | <================> |          MES (Execution)     |

|       SAP S/4HANA / Oracle        |   Production Order |  Dassault Apriso / Opcenter  |

+-----------------------------------+   & Goods Movement |+-----------------------------+

| • Business Orders & Forecasts     |   Reconciliation   | • Station-level Dispatching  |

| • Financial Accounting & Costing  |                    | • WIP (Work-in-Progress)     |

| • Procurement & Vendor POs        |                    | • Tool Interlocks & Poka-Yoke|

| • Enterprise Inventory Valuation  |                    | • Serialized Genealogy       |

+-----------------------------------+                    +------------------------------+

```



---



### 2. Deep Dive into Individual Platform Architectures



#### A. Product Lifecycle Management (PLM)

- **Market Leading Platforms**: Siemens Teamcenter, Dassault Systèmes 3DEXPERIENCE (CATIA / ENOVIA), PTC Windchill.

- **Core Domain**: Manages the complete product lifecycle from concept design to retirement.

  - 3D CAD geometry, geometric dimensioning and tolerancing (GD&T).

  - Engineering Change Management (ECM): Engineering Change Requests (ECR) -> Engineering Change Orders (ECO).

  - Variant Configuration: Governing the modular product architecture (e.g., engine options, interior trims, regional lighting regulations).

  - Engineering BOM (EBOM) authoring.



#### B. Manufacturing Execution System (MES / MOM)

- **Market Leading Platforms**: Dassault Systèmes DELMIA Apriso, Siemens Opcenter Execution, Rockwell FactoryTalk ProductionCentre, SAP ME/MII.

- **Core Domain**: Shop-floor command, control, and visibility in real time.

  - **Work Order Dispatching**: Breaking down a SAP daily production order into discrete station operations.

  - **Traceability & Genealogy**: Creating the "birth history" record of every vehicle chassis (VIN). Recording which supplier batch of airbags, steering rack, and brake booster was bolted into which VIN.

  - **Poka-Yoke (Error Proofing)**: Electronic interlocks preventing a car from advancing to the next conveyor station if an operation failed (e.g., if a critical suspension bolt was torqued to 35 Nm instead of the required 50 Nm, the lift table will not release).

  - **OEE & Scrap Accounting**: Real-time logging of micro-stops, cycle times, and scrap parts.



#### C. Enterprise Resource Planning (ERP)

- **Market Leading Platforms**: SAP S/4HANA (Manufacturing / Discrete Industries modules: PP, QM, MM, PM, CO).

- **Core Domain**: Enterprise logistics, resource planning, and financial ledgers.

  - **SAP PP (Production Planning)**: Master Production Schedule (MPS), Material Requirements Planning (MRP), Planned Orders, Capacity Requirements Planning.

  - **SAP MM (Materials Management)**: Purchasing, vendor evaluation, inventory management, Goods Receipt (Movement Type 101), Goods Issue (Movement Type 261).

  - **SAP QM (Quality Management)**: Inspection lots, vendor defect notification, audit management.

  - **SAP PM (Plant Maintenance)**: Maintenance orders, spare parts inventory, technician work assignment.



---



### 3. Integration Patterns & Data Exchange Protocols



Connecting PLM, MES, and ERP is the bread-and-butter of LTIMindtree manufacturing consultants.



#### Flow 1: PLM to MES (Product Engineering to Shop Floor)

- **Payload**: EBOM transformation into MBOM, 3D animated visual work instructions, routing sheets, CAD inspection points, and engineering change notices (ECO).

- **Integration Mechanism**: Asynchronous messaging via Enterprise Service Bus (ESB) / Apache Kafka or RESTful APIs using standardized XML schemas (PLM XML / STEP AP242).

- **Failure Mode & Containment**: If an ECO modifies a bracket hole tolerance in PLM but fails to sync with MES, robots will drill the old pattern, resulting in catastrophic chassis scrap. LTIMindtree consultants design strict reconciliation queues with automated validation checks.



#### Flow 2: ERP to MES (Business Planning to Factory Dispatch)

- **Payload**: Released Production Orders (SAP Order Number, scheduled start/end dates, material numbers, target quantities, planned routing).

- **Integration Mechanism**:

  - SAP IDoc (Intermediate Document), specifically `LOIPRO` (Logistics Production Order IDoc) pushed via SAP Process Orchestration (PO) or SAP Integration Suite to MES.

  - Modern Pattern: SAP OData / REST APIs consumed by MES microservices.



#### Flow 3: MES to ERP (Factory Confirmation to Financial Ledger)

- **Payload**:

  - **Production Confirmation**: Quantity completed, scrap quantity, actual labor hours, actual machine hours (triggers SAP Movement Type 101: Goods Receipt of finished car).

  - **Component Consumption (Backflushing)**: Recording the exact quantities of parts consumed from inventory (triggers SAP Movement Type 261: Goods Issue against production order).

  - **Quality Inspection Results**: Triggering automated release of inspection lots.

- **Integration Mechanism**: BAPI (Business Application Programming Interface) calls, e.g., `BAPI_PRODORDCONF_CREATE_TT` (Production Order Confirmation) executed over RFC (Remote Function Call) or REST API.



---



### 4. Technical Summary: The B2MML Standard



To prevent proprietary lock-in when connecting ERP and MES, the World Batch Forum and MESA International developed **B2MML (Business to Manufacturing Markup Language)**.

- B2MML is an XML/JSON implementation of the ANSI/ISA-95 family of standards.

- Standardized schemas include:

  - `ProductionSchedule.xsd` (ERP -> MES: What to produce).

  - `ProductionPerformance.xsd` (MES -> ERP: What was actually produced).

  - `MaterialModel.xsd` (BOM and material definitions).

  - `EquipmentModel.xsd` (Physical plant layout and machine work centers).

