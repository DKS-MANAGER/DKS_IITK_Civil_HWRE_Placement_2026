# Data Validation, Quality Assurance & Software Testing

## Functional Testing, Boundary Value Analysis, UAT & the Defect Lifecycle



---



### 1. Fundamentals of Software Quality Assurance (QA)



In IT consulting, software defects deployed to an automotive factory can trigger physical conveyor crashes, incorrect robotic weld positions, or false-negative battery cell approvals. Testing is therefore disciplined and mathematically structured.



```

+---------------------------------------------------------------------------------------------------+

|                                  THE TESTING PYRAMID IN AUTOMOTIVE IT                             |

+---------------------------------------------------------------------------------------------------+

|             / \                                                                                   |

|            /   \                  USER ACCEPTANCE TESTING (UAT)                                   |

|           /     \                 • Plant Managers & Line Operators validate real shop scenarios  |

|          /-------\                                                                                |

|         /         \               SYSTEM INTEGRATION TESTING (SIT)                                |

|        /           \              • End-to-end data flow: PLC -> Edge -> MES -> SAP S/4HANA       |

|       /-------------\                                                                             |

|      /               \            INTEGRATION TESTING                                             |

|     /                 \           • API endpoints, Database read/writes, MQTT broker connectivity |

|    /-------------------\                                                                          |

|   /                     \         UNIT TESTING (PyTest, JUnit)                                    |

|  /                       \        • Mathematical formulas (OEE, MTBF), boundary values, class logic|

+---------------------------------------------------------------------------------------------------+

```



---



### 2. Test Design Techniques: Equivalence Partitioning & Boundary Value Analysis



When testing manufacturing parameters (e.g., an automated torque tool that must accept tightening values between **40.0 Nm and 50.0 Nm**):



```

                       VALID EQUIVALENCE CLASS

                       [40.0 Nm  <--->  50.0 Nm]

                  +---------------------------------+

                  |                                 |

   INVALID CLASS 1|                                 | INVALID CLASS 2

   (Under-Torque) |                                 | (Over-Torque)

   [ < 40.0 Nm ]  |                                 | [ > 50.0 Nm ]

------------------+---------------------------------+-------------------> Torque (Nm)

         |        |        |               |        |        |

        39.0     39.9     40.0            50.0     50.1     51.0

                  ^        ^               ^        ^

                  |        |               |        |

                  +--------+---------------+--------+

                       BOUNDARY VALUE TEST POINTS

```



#### Test Execution Table:

| Test ID | Input Value | Class Tested | Expected System Behavior |

| :--- | :--- | :--- | :--- |

| **TC-01** | `35.0 Nm` | Invalid Low | Rejection; Red indicator; Interlock engaged |

| **TC-02** | `39.9 Nm` | Lower Boundary Just Below | Rejection; Red indicator; Interlock engaged |

| **TC-03** | `40.0 Nm` | Lower Boundary Exactly On | Acceptance; Green indicator; Carrier advance |

| **TC-04** | `45.0 Nm` | Nominal Valid Center | Acceptance; Green indicator; Carrier advance |

| **TC-05** | `50.0 Nm` | Upper Boundary Exactly On | Acceptance; Green indicator; Carrier advance |

| **TC-06** | `50.1 Nm` | Upper Boundary Just Above | Rejection; Red indicator; Interlock engaged |

| **TC-07** | `60.0 Nm` | Invalid High | Rejection; Red indicator; Interlock engaged |

| **TC-08** | `"ABC"` / `NULL` | Invalid Type / Missing | Exception caught; Tool communication error |



---



### 3. Production Unit Testing with Python `pytest`



The following snippet shows automated unit test suites for an automotive OEE calculation engine:



```python

import pytest



def calculate_oee(availability: float, performance: float, quality: float) -> float:

    # Computes Overall Equipment Effectiveness (OEE)

    # Inputs must be floats between 0.0 and 1.0

    for param_name, val in [('Availability', availability), 

                            ('Performance', performance), 

                            ('Quality', quality)]:

        if not isinstance(val, (int, float)):

            raise TypeError(f"{param_name} must be numeric.")

        if not (0.0 <= val <= 1.0):

            raise ValueError(f"{param_name} must be between 0.0 and 1.0. Given: {val}")

    

    return round(availability * performance * quality, 4)





# PyTest Test Suite

class TestOEEEngine:

    

    def test_ideal_oee(self):

        # World-class ideal manufacturing scenario

        assert calculate_oee(1.0, 1.0, 1.0) == 1.0



    def test_nominal_automotive_oee(self):

        # Realistic automotive line: 90% Avail, 85% Perf, 98% Qual

        expected = round(0.90 * 0.85 * 0.98, 4)

        assert calculate_oee(0.90, 0.85, 0.98) == expected



    def test_zero_availability(self):

        # Line completely shut down all shift

        assert calculate_oee(0.0, 0.95, 0.99) == 0.0



    @pytest.mark.parametrize("invalid_val", [-0.1, 1.01, 2.5, -10.0])

    def test_out_of_bounds_inputs(self, invalid_val):

        # Boundary values outside [0, 1] must raise ValueError

        with pytest.raises(ValueError):

            calculate_oee(invalid_val, 0.8, 0.9)

        with pytest.raises(ValueError):

            calculate_oee(0.8, invalid_val, 0.9)



    def test_type_error_handling(self):

        # Strings or None inputs must raise TypeError

        with pytest.raises(TypeError):

            calculate_oee("90%", 0.8, 0.9)

        with pytest.raises(TypeError):

            calculate_oee(0.8, None, 0.9)

```



---



### 4. The Defect Lifecycle & Root Cause Analysis (8D Methodology)



When a defect is discovered during factory deployment, it travels through a standardized lifecycle inside Jira or Azure DevOps:



```

[ NEW ] --------> [ ASSIGNED ] --------> [ IN PROGRESS ]

                     |                         |

                     v                         v

                 [ REJECTED ]            [ RESOLVED / FIXED ]

                                               |

                                               v

                                         [ RETESTING ]

                                          /         \

                             (Failed Retest)       (Passed Retest)

                                        /             \

                                       v               v

                             [ RE-OPENED ]         [ CLOSED ]

```



#### The 8 Disciplines (8D) Problem-Solving Framework:

When a high-severity bug causes production stoppage at a European automotive client, consultants apply the **8D method**:

- **D1: Establish the Team**: Bring together the MES functional consultant, PLC engineer, and software QA.

- **D2: Describe the Problem**: Specify VIN numbers, station ID, error codes, and exact timestamps.

- **D3: Implement Immediate Containment**: Fall back to manual paper routing or bypass station interlock with 100% manual quality audit.

- **D4: Identify Root Cause (5-Whys)**:

  - *Why did the vehicle stall?* The MES server failed to send the engine code.

  - *Why did MES fail?* The database connection pool was exhausted.

  - *Why was it exhausted?* Connections were not closed after reading torque data.

  - *Why were they not closed?* A missing `finally:` block in the Python edge script.

  - *Why was it missing?* The code was committed without automated peer review or unit tests.

- **D5: Choose Permanent Corrective Action**: Implement context managers (`with` statements) and configure connection pooling limits.

- **D6: Implement & Validate PCA**: Deploy hotfix to staging, run 10,000 simulated torque requests.

- **D7: Prevent Recurrence**: Add automated linting checks (SonarQube) in the CI/CD pipeline.

- **D8: Congratulate the Team**: Document resolution in knowledge repository and close ticket.

