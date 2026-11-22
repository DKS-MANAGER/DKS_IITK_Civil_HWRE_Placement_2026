# Cloud & IIoT Architecture for Smart Manufacturing

## AWS IoT Core, Azure IoT Hub, Kafka Streaming & Time-Series Data Pipelines



---



### 1. End-to-End Industrial Telemetry Pipeline Architecture



Connecting hundreds of industrial robots, CNC machines, and torque tools to enterprise analytics requires an asynchronous, fault-tolerant ingestion pipeline:



```

+-----------------------------------------------------------------------------------------------------------------+

|                                 SMART FACTORY CLUSTER CLOUD ARCHITECTURE                                        |

+-----------------------------------------------------------------------------------------------------------------+

| SHOP FLOOR (OT)           EDGE GATEWAY (L2/L3)         INGESTION (Cloud)       STREAM / STORE        ANALYTICS  |

|                                                                                                                 |

| [KUKA Welding Robot]  \                                                                                         |

|   (Profinet / IO-Link) \                                                                                        |

|                         ==> [Edge PC / IPC]          ==> [Azure IoT Hub /  ==> [Kafka / Event  ==> [Databricks/ |

| [Atlas Copco Tool]     /    - Protocol Translation        AWS IoT Core]          Hubs Broker]       Spark Engine]

|   (Open Protocol)     /     - OPC-UA to MQTT              - TLS 1.3 Auth         - Partitions        - OEE / ML |

|                      /      - Sparkplug B Formatter       - Message Routing      - Consumer Grps         |      |

| [Paint Bell Atomizer]/      - Local Store-and-Forward                                                    v      |

|   (Modbus TCP)              - Anomaly Filter (< 5ms)                                               [Time-Series |

|                                                                                                     ADX / Influx|

|                                                                                                     Delta Lake] |

+-----------------------------------------------------------------------------------------------------------------+

```



---



### 2. Edge-to-Cloud Messaging Protocols: Kafka vs. MQTT



| Protocol Characteristic | MQTT (Message Queuing Telemetry Transport) | Apache Kafka (Distributed Event Streaming) |

| :--- | :--- | :--- |

| **Architectural Role** | Ingestion from Edge / Field devices | Enterprise Backbone / High-throughput Streaming |

| **Payload Size** | Lightweight (kilobytes, bytes) | Medium to Large (megabytes per batch) |

| **Connection Model** | Long-lived persistent TCP connection per device | Distributed Producer-Consumer cluster |

| **Message Retention** | Volatile (deleted once delivered to subscriber) | Durable (retained on disk for days/weeks by offset) |

| **Replayability** | No (cannot rewind broker) | Yes (consumers can rewind offsets to replay data) |

| **Ideal Positioning** | Factory Robot -> Azure IoT Hub | Azure IoT Hub -> Spark / Data Warehouse |



---



### 3. AWS IoT Core vs. Azure IoT Hub Comparison



Both hyperscalers offer specialized manufacturing architectures. LTIMindtree consultants implement both depending on European client commitments:



#### A. Microsoft Azure (Predominant in European Manufacturing & German OEMs)

- **Azure IoT Edge**: Deploys Docker container modules on factory-floor hardware (e.g., running edge AI inference for visual weld inspection).

- **Azure IoT Hub**: Managed cloud gateway managing bidirectional device identities, x.509 certificate authentication, and device digital twins.

- **Azure Digital Twins**: Graph-based modeling of the entire factory topology (Factory -> Building -> Line -> Cell -> Robot).

- **Azure Data Explorer (ADX / Kusto)**: High-speed append-only time-series database capable of querying billions of telemetry events in milliseconds.



#### B. Amazon Web Services (AWS)

- **AWS IoT Greengrass**: Edge runtime for Lambda functions, Docker containers, and local MQTT brokers.

- **AWS IoT SiteWise**: Specialized industrial IoT service that collects, models, and computes asset metrics (OEE, availability) with built-in OPC-UA connectors.

- **Amazon Timestream / S3 Delta Lake**: Cost-effective long-term telemetry lakehouse storage.



---



### 4. Edge Resilience Pattern: Store-and-Forward Architecture



A critical interview topic is **Network Disconnection Resilience**:

- *Scenario*: The factory fiber optic connection to the cloud is severed for 4 hours during a construction incident. Does the assembly line stop?

- *Architectural Solution*:

  1. The edge gateway runs a local lightweight broker (e.g., Mosquitto or SQLite buffer) in a **Store-and-Forward** queue.

  2. Mission-critical local PLC-to-MES interlocks continue operating entirely on the local plant LAN with sub-millisecond determinism.

  3. All sensor telemetry is spooled locally to non-volatile SSD storage with timestamp preservation.

  4. Once cloud WAN connectivity is restored, the edge gateway initiates a throttled back-pressure replay to the cloud broker, back-filling historical telemetry without dropping a single event.

