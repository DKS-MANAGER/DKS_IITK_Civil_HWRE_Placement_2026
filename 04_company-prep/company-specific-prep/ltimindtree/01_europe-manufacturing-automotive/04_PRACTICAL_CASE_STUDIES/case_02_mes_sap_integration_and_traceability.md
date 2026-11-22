# Case Study 02: MES to SAP S/4HANA Integration & Shop-Floor Traceability

## Closed-Loop Production Execution, Backflushing & EV Battery Cell Serialization



---



### 1. Executive Summary & Client Context

- **Client**: Major Scandinavian Commercial Vehicle & Bus Manufacturer (Stockholm battery assembly facility).

- **Business Challenge**: The client transitioned an engine plant to assemble 800V lithium-ion battery packs for electric trucks. SAP S/4HANA managed global procurement, while Dassault DELMIA Apriso MES managed the cleanroom assembly line. Because order confirmations and material consumption (backflushing) were performed in batch mode at the end of each shift, raw material inventory discrepancies exceeded **18%**, and defective battery modules were discovered after full pack casing closure, incurring massive disassembly costs.

- **Engagement Goal**: Architect a real-time, bidirectional integration between Apriso MES and SAP S/4HANA PP/MM/QM modules, enabling serialized cell-to-pack genealogy and instant inventory goods movements.



---



### 2. Integration Architecture & Message Topology



```

+-----------------------------------------------------------------------------------------------------------------+

|                                 CASE 02: MES TO SAP S/4HANA DATA FLOW                                           |

+-----------------------------------------------------------------------------------------------------------------+

| SAP S/4HANA (Enterprise ERP)                SAP INTEGRATION SUITE / KAFKA            DELMIA APRISO (MES MOM)    |

|                                                                                                                 |

| [Production Planning - PP]                                                                                      |

|   - Planned Orders Released    =====> [SAP PO / Event Mesh]        =====> [Apriso Inbound Adapter]              |

|   - IDoc LOIPRO (BOM + Routing)         - Topic: sap.order.released        - Transforms to B2MML Order          |

|                                         - XML to JSON mapping              - Generates Shop Floor Work Orders   |

|                                                                                                                 |

| [Materials Management - MM]                                                                                     |

|   - Goods Receipt (Mvt 101)    <===== [REST API / OData v4]        <===== [Apriso Outbound Service]             |

|   - Backflushing (Mvt 261)              - Endpoint: /sap/cpi/confirm       - Station 80 Pack Assembly Pass      |

|                                         - Idempotency Key: Pack_UUID       - Flushes 12 Modules + 1 BMS         |

|                                                                                                                 |

| [Quality Management - QM]                                                                                       |

|   - Inspection Lot Release     <===== [SAP RFC BAPI]               <===== [Apriso Quality Gate]                 |

|   - Defect Notification                 - BAPI_INSPOPER_RECORDRESULTS      - Hi-Pot Insulation Test Complete    |

+-----------------------------------------------------------------------------------------------------------------+

```



---



### 3. Concrete Integration Challenge: Preventing Duplicate Confirmations (Idempotency)



When high-frequency MES stations trigger SAP goods movements, network glitches can cause duplicate requests. If a Goods Issue (Movement 261) is executed twice, inventory is deducted double, throwing enterprise financial ledgers into chaos.



#### Architectural Solution: Cryptographic Idempotency Tokens

1. The MES generates a unique deterministic confirmation token for every completed operation:

   $$\text{Token} = \text{SHA256}(\text{Pack\_VIN} + \text{Operation\_ID} + \text{Batch\_Number})$$

2. The middleware caches tokens in a Redis in-memory table with a 24-hour TTL.

3. If a retry arrives with an identical token, the middleware returns the cached HTTP 200 response without hitting SAP S/4HANA.



---



### 4. Serialized Battery Genealogy Data Structure



The integration captures an unbroken physical-to-digital hierarchy stored in the MES database and cross-referenced in SAP:



```

[Battery Pack VIN: WDB9634031L890123]

   |---> Sub-Pack Module 01 [Serial: MOD-NMC-2026-9081]

   |        |---> Cell 01 [2D Matrix: CL-2170-0019283] -> OCV: 3.652V, IR: 12.4 mOhm, Batch: CATL-B4-09

   |        |---> Cell 02 [2D Matrix: CL-2170-0019284] -> OCV: 3.651V, IR: 12.5 mOhm, Batch: CATL-B4-09

   |        |---> Cell 03..96

   |---> Sub-Pack Module 02..12

   |---> Battery Management System (BMS) [Serial: BMS-HW04-SW3192]

   |---> Liquid Cooling Plate [Serial: COL-PLT-88219] -> Helium Leak Test: 1.2e-6 mbar*L/s (PASS)

```



#### Consulting Business Impact:

- **Zero Inventory Drift**: Raw material inventory accuracy improved from 82% to **99.8%**.

- **100% Audit Compliance**: Complete genealogy allowed the client to meet the European Union Battery Regulation (EU 2023/1542) 18 months ahead of the mandatory deadline.

- **Rework Cost Avoidance**: Sub-module defect detection before casing closure saved **€3.4M in scraped thermal gap filler and damaged aluminum pack enclosures**.

