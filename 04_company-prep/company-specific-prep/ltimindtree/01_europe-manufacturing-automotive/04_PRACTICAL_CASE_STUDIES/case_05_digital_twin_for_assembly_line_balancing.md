# Case Study 05: Digital Twin for Assembly Line Balancing & Throughput Optimization

## Discrete-Event Simulation, Takt Time Analysis & Bottleneck Elimination



---



### 1. Executive Summary & Client Context

- **Client**: French Multinational Automotive Manufacturer (Flins Assembly Plant).

- **Business Challenge**: The plant introduced a new electric crossover model onto the same flexible final assembly line producing existing ICE hatchbacks. The blended line target throughput was **55 jobs per hour (JPH)**, corresponding to a **Takt Time of 65.45 seconds**. However, actual production stalled at **44 JPH**, creating severe buffer starvation and costing the OEM **€22,000 per lost production hour**.

- **Engagement Goal**: Build a physics-informed **Discrete-Event Simulation (DES) Digital Twin** of the 68-station Trim-Chassis-Final (TCF) line to identify dynamic bottlenecks, optimize worker task assignments, and re-balance the line to achieve 55 JPH.



---



### 2. Takt Time, Cycle Time & Line Balancing Theory



```

+---------------------------------------------------------------------------------------------------+

|                                 LINE BALANCING CONCEPTS & FORMULATIONS                            |

+---------------------------------------------------------------------------------------------------+

| 1. TAKT TIME (The rhythm of customer demand):                                                     |

|               Available Net Production Time per Shift (Seconds)                                   |

|   Takt Time = --------------------------------------------------                                  |

|                      Customer Demand per Shift (Units)                                            |

|   Example: (450 Mins * 60) / 412 Units = 27,000 / 412 = 65.5 Seconds / Vehicle                    |

+---------------------------------------------------------------------------------------------------+

| 2. LINE BALANCING EFFICIENCY (LBE):                                                               |

|          Sum of all Station Work Task Times (Total Work Content)                                  |

|   LBE = ---------------------------------------------------------- * 100                          |

|             (Number of Work Stations) * (Bottleneck Station Cycle Time)                           |

+---------------------------------------------------------------------------------------------------+

| 3. BUFFER SIZING (Conveyor Accumulation):                                                         |

|   Decouples variance between stations with high stochastic cycle times.                           |

+---------------------------------------------------------------------------------------------------+

```



---



### 3. Digital Twin Simulation Experimentation



The consulting team ingested 14 days of high-resolution PLC cycle time telemetry into a discrete-event simulation model (Siemens Tecnomatix Plant Simulation / Python SimPy):



```python

import simpy

import random

import numpy as np



class AutomotiveAssemblyStation:

    # Models a single station in a mixed-model automotive line

    

    def __init__(self, env, name, mean_ice_time, mean_ev_time, std_dev):

        self.env = env

        self.name = name

        self.mean_ice_time = mean_ice_time

        self.mean_ev_time = mean_ev_time

        self.std_dev = std_dev

        self.res = simpy.Resource(env, capacity=1)

        self.completed_jobs = 0



    def process_vehicle(self, vin, is_ev):

        with self.res.request() as req:

            yield req

            # Stochastically sample cycle time based on powertrain

            base_time = self.mean_ev_time if is_ev else self.mean_ice_time

            actual_time = max(10.0, np.random.normal(base_time, self.std_dev))

            yield self.env.timeout(actual_time)

            self.completed_jobs += 1

```



#### Simulation Findings:

1. **The Dynamic Bottleneck (Station 38 - High Voltage Cable Routing)**:

   - ICE vehicles required only 42 seconds at this station (well below the 65.5s Takt Time).

   - EV models required **84 seconds** because workers had to manually thread the orange shielded 800V high-voltage cable harness through the center tunnel.

   - When the production mix scheduled three consecutive EV models, Station 38 blocked Station 37 and starved Station 39, triggering line-wide propagation delays.



---



### 4. Consulting Interventions & Results

1. **Task Redistribution (Line Re-Balancing)**:

   - Split Station 38 tasks: Transferred high-voltage junction box grounding (18 seconds) to upstream Station 37, reducing Station 38 EV cycle time from 84s to **66 seconds**.

2. **Algorithmic Vehicle Sequencing (MES Scheduling Optimization)**:

   - Enforced a strict production scheduling rule in SAP/MES: **No more than two EV vehicles may be scheduled consecutively** (Mix rule: Maximum 1 EV per 2 ICE vehicles).

3. **Decoupling Buffer Installation**:

   - Installed a 4-car overhead accumulation buffer between Trim Line 1 and Chassis Marriage.



#### Measurable Results:

- Line Throughput increased from 44 JPH to **54.6 JPH** (99.3% of target).

- Line Balance Efficiency (LBE) improved from 74.2% to **89.5%**.

- Factory delivered an additional **85 vehicles per day**, generating **€37.4M in incremental revenue**.

