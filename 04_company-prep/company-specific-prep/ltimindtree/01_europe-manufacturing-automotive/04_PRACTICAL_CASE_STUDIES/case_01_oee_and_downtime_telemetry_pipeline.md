# Case Study 01: OEE & Downtime Telemetry Pipeline Architecture

## Real-Time Shop-Floor IIoT Telemetry, Loss Classification & Root Cause Analysis



---



### 1. Executive Summary & Client Context

- **Client**: Premier German Luxury Passenger Car OEM (Munich plant producing 1,200 vehicles/day).

- **Business Challenge**: The Body-in-White (BIW) robotic welding line was experiencing unpredicted micro-stops (stops under 3 minutes) resulting in an apparent OEE of **61.4%**, well below the target benchmark of **82.0%**. Because manual shift logs only captured major stoppages (>10 mins), the plant lost an estimated **€18.5M annually** in unrecorded line starvation and minor robotic interlocks.

- **Engagement Goal**: Design and deploy a real-time, automated IIoT edge telemetry pipeline across 180 robotic weld stations to stream cycle times, classify micro-stops automatically, and compute live OEE without operator manual logging.



---



### 2. Physical & Systems Architecture



```

+-----------------------------------------------------------------------------------------------------------------+

|                               CASE 01: END-TO-END IIoT TELEMETRY ARCHITECTURE                                   |

+-----------------------------------------------------------------------------------------------------------------+

| SHOP FLOOR (OT)           EDGE COMPUTING             STREAM PROCESSING          STORAGE & SERVING       CONSUMPTION|

|                                                                                                                 |

| [180x KUKA Spot Welders]                                                                                        |

|   (Profinet / CP-1616)                                                                                          |

|          \                                                                                                      |

|           ===> [Siemens IPC 427E]   ==> [Azure IoT Hub]  ==> [Azure Databricks]  ==> [Azure Data      ==> [Power BI |

| [Laser Seam Brazer]    - Node-RED / C++    - AMQP / MQTT     - Structured           Explorer (ADX)]     Plant Ops   |

|   (OPC-UA Server)        OPC-UA Client       (TLS 1.3)         Streaming            - Kusto Engine      Dashboard   |

|          /             - Sparkplug B       - Symmetric Keys  - 10-sec micro-batch   - Partitioned by    (< 1 sec    |

| [Conveyor PLC S7-1500]/  Packaging         - Device Twins    - State Machine          Date / Line       refresh)    |

|   (DB Polling 100ms)   - 5GB Local Buffer                      Downtime Classifier                                  |

+-----------------------------------------------------------------------------------------------------------------+

```



---



### 3. Detailed Data Pipeline Implementation



#### A. Telemetry Payload Schema (JSON over MQTT)

Every station emits an event on cycle start, cycle complete, or state change:



```json

{

  "plant_id": "DE_MUC_01",

  "line_id": "BIW_LINE_B",

  "station_id": "ST_040_ROB_02",

  "timestamp": "2026-11-19T08:14:22.105Z",

  "event_type": "CYCLE_COMPLETE",

  "payload": {

    "vin_chassis": "WBA33AY08SFP91024",

    "cycle_duration_sec": 58.4,

    "rated_cycle_sec": 55.0,

    "welds_executed": 38,

    "tip_temperature_c": 312.4,

    "air_pressure_bar": 6.2,

    "status": "PASS"

  }

}

```



#### B. The Automated Downtime State Machine (PySpark / Python Logic)

The edge and stream processor run an event-driven state machine to categorize stops into the **Six Big Losses of TPM**:



```python

def classify_station_event(prev_event_time, current_event_time, rated_cycle_sec, plc_fault_code):

    delta_sec = (current_event_time - prev_event_time).total_seconds()

    

    if delta_sec <= rated_cycle_sec * 1.10:

        return "NORMAL_OPERATION", 0.0

    

    excess_sec = delta_sec - rated_cycle_sec

    

    if plc_fault_code != 0:

        if excess_sec > 300.0:

            return "UNPLANNED_BREAKDOWN_MAJOR", excess_sec

        else:

            return "UNPLANNED_BREAKDOWN_MINOR", excess_sec

    else:

        if excess_sec < 180.0:

            return "MICRO_STOP_IDLING", excess_sec

        else:

            return "LINE_STARVATION_OR_BLOCKAGE", excess_sec

```



---



### 4. Mathematical OEE Impact & Financial ROI



#### Baseline Performance (Before Consulting Engagement):

- **Planned Shift Time**: 480 mins (8 hours) minus 30 mins scheduled lunch = 450 mins (27,000 sec).

- **Total Parts Produced**: 340 car bodies.

- **Good Parts**: 332 bodies (8 rejected for weld defects).

- **Logged Major Downtime**: 65 minutes.

- **Unrecorded Micro-Stops (Discovered by Telemetry)**: 58 minutes.

- **Ideal Cycle Time per Body**: 55 seconds.



$$\text{Actual Operating Time} = 450 - (65 + 58) = 327 \text{ mins} = 19,620 \text{ sec}$$

$$\text{Availability} = \frac{327}{450} = 72.67\%$$

$$\text{Performance} = \frac{340 \times 55 \text{ sec}}{19,620 \text{ sec}} = \frac{18,700}{19,620} = 95.31\%$$

$$\text{Quality} = \frac{332}{340} = 97.65\%$$

$$\text{Baseline OEE} = 0.7267 \times 0.9531 \times 0.9765 = \mathbf{67.63\%}$$



#### Post-Implementation Improvements:

1. By uncovering that 58 minutes of micro-stops were caused by electrode cap dressing collisions between Robot 2 and Robot 3, the consulting team reprogrammed the PLC robotic interlocking logic.

2. Micro-stops dropped from 58 minutes to 9 minutes per shift.

3. Availability rose to $83.55\%$, lifting overall line OEE to **77.80%** (a 10.17% absolute gain).

4. Additional output: +28 completed car bodies per shift = **€14.2M recovered capacity annually**.

