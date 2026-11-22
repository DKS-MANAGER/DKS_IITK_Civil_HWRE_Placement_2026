# High-Yield Revision Cheat Sheet: Manufacturing & Automotive IT

## 2-Page Rapid Cramming Guide of Core Formulas, Standards, Schemas & Buzzwords



---



### 1. The Core Mathematical Equations



```

+---------------------------------------------------------------------------------------------------+

| 1. OVERALL EQUIPMENT EFFECTIVENESS (OEE):                                                         |

|    OEE = Availability (A) * Performance (P) * Quality (Q)                                         |

|    • Availability = (Planned Time - Downtime) / Planned Time                                      |

|    • Performance  = (Total Output * Ideal Cycle Time) / Operating Time                            |

|    • Quality      = (Total Output - Scrap Output) / Total Output                                  |

+---------------------------------------------------------------------------------------------------+

| 2. RELIABILITY & MAINTENANCE:                                                                     |

|    • MTBF (Mean Time Between Failures) = Total Operating Hours / Number of Failures               |

|    • MTTR (Mean Time to Repair)        = Total Breakdown Hours / Number of Failures               |

|    • Failure Rate (Lambda)             = 1 / MTBF                                                 |

|    • Line Availability                 = MTBF / (MTBF + MTTR)                                     |

+---------------------------------------------------------------------------------------------------+

| 3. LINE PACING & CAPACITY:                                                                        |

|    • Takt Time = Net Available Working Time per Shift / Customer Demand per Shift                 |

|    • Line Balance Efficiency (LBE) % = (Total Task Times) / (Num Stations * Bottleneck Time) * 100|

|    • Jobs Per Hour (JPH) = 3600 / Takt Time (Seconds)                                             |

+---------------------------------------------------------------------------------------------------+

```



---



### 2. The ISA-95 Functional Hierarchy (Instant Recall)

- **Level 4 (Enterprise)**: SAP S/4HANA / Oracle ERP - Months/Weeks. Business planning, vendor POs, financial accounting, inventory valuation.

- **Level 3 (Operations Management)**: Apriso / Siemens Opcenter MES - Shifts/Minutes. Detailed scheduling, dispatching, WIP tracking, serialized genealogy, tool interlocks.

- **Level 2 (Supervisory Control)**: SCADA / HMI (WinCC, Ignition) - Seconds. Real-time monitoring, alarm handling.

- **Level 1 (Direct Control)**: PLC / DCS (Siemens S7, Rockwell ControlLogix) - Milliseconds. Deterministic ladder logic, PID loops.

- **Level 0 (Physical Process)**: Presses, weld guns, robots, conveyors, sensors.



---



### 3. The Enterprise Digital Thread

- **PLM -> MES**: Engineering BOM (EBOM) -> Manufacturing BOM (MBOM) + 3D Visual Work Instructions.

- **ERP -> MES**: Released Production Order (`LOIPRO` IDoc / B2MML).

- **MES -> ERP**: Production Confirmation (actual units completed) + Goods Issue / Backflushing (Movement Type 261) + Goods Receipt (Movement Type 101).



---



### 4. Automotive Plant Shops Progression

$$\text{Press Shop (Stamping)} \longrightarrow \text{Body-in-White (Robotic Welding)} \longrightarrow \text{Paint Shop (CED/Topcoat)} \longrightarrow \text{Final Assembly (Trim-Chassis-Final [TCF])} \longrightarrow \text{EOL Testing}$$



---



### 5. High-Frequency Technical Buzzwords & Acronyms

- **Poka-Yoke**: Mistake-proofing mechanism preventing human assembly error.

- **Andon**: Visual signal board notifying team leaders of station quality/downtime incidents.

- **OPC-UA**: Industrial machine communication standard featuring semantic object modeling.

- **MQTT**: Lightweight pub-sub protocol with broker architecture, ideal for low-bandwidth IoT telemetry.

- **Store-and-Forward**: Edge gateway buffering telemetry locally on disk during WAN outages.

- **ASPICE**: Automotive Software Process Improvement and Capability Determination.

- **EU Battery Passport**: Digital record mandated by 2027 tracking EV battery carbon footprint and ethical material sourcing.

