# Case Study 03: Predictive Maintenance Architecture & Anomaly Detection

## Stamping Press Vibration Telemetry, Feature Extraction & Remaining Useful Life (RUL)



---



### 1. Executive Summary & Client Context

- **Client**: Tier-1 German Automotive Body Stamping & Chassis Component Supplier.

- **Business Challenge**: The plant operated five 4,000-ton transfer stamping presses forming critical high-strength steel vehicle pillars. A single catastrophic bearing seizure in the main eccentric flywheel caused an unplanned 36-hour shutdown, costing **€480,000 in expedited freight, replacement bearings, and OEM line stoppage penalties**.

- **Engagement Goal**: Transition from calendar-based preventative maintenance (greasing every 30 days) to an automated **Condition-Based Predictive Maintenance (PdM)** architecture using high-frequency vibration and temperature telemetry to detect bearing micro-spalling 14 days prior to failure.



---



### 2. Physical Sensing & Data Ingestion Pipeline



```

+-----------------------------------------------------------------------------------------------------------------+

|                               CASE 03: PREDICTIVE MAINTENANCE PIPELINE                                          |

+-----------------------------------------------------------------------------------------------------------------+

| PHYSICAL ASSET             EDGE EXTRACTION            STREAM INGESTION           MACHINE LEARNING      CMMS / SAP PM|

|                                                                                                                 |

| [Main Flywheel Bearing]                                                                                         |

|   - Tri-axial Accelerometer                                                                                     |

|     (10 kHz Sampling Rate)                                                                                      |

|          \                                                                                                      |

|           ===> [Edge IPC: NI CompactRIO] ==> [MQTT Sparkplug B] ==> [Kafka Ingest]  ==> [ML Inference] ==> [SAP PM     |

| [Hydraulic Pump Drive]   - FFT Spectral Analysis   - AWS IoT Core     - Topic: plant.    - Random Forest  Work Order]   |

|   - PT100 Temp RTD       - RMS Acceleration          (TLS Auth)         vibration.feats    Classifier     - Priority 2: |

|          /               - Peak-to-Peak Velocity                        - 10-sec sliding - Autoencoder      Replace     |

| [Motor Current Phase]/   - Kurtosis & Crest Factor                        window           Anomaly Score    Bearing     |

+-----------------------------------------------------------------------------------------------------------------+

```



---



### 3. Vibration Signal Processing & Feature Engineering



Raw vibration waveforms at 10,000 samples/sec cannot be piped directly to cloud databases due to bandwidth limitations. The edge processor computes statistical time-domain and frequency-domain features:



#### Mathematical Feature Formulations:

1. **Root Mean Square (RMS) Acceleration (Overall energy)**:

   $$\text{RMS} = \sqrt{\frac{1}{N} \sum_{i=1}^N x_i^2}$$

2. **Kurtosis (Sensitivity to transient impacts/spalls in early bearing faults)**:

   $$\text{Kurtosis} = \frac{\frac{1}{N} \sum_{i=1}^N (x_i - \bar{x})^4}{\left(\frac{1}{N} \sum_{i=1}^N (x_i - \bar{x})^2\right)^2}$$

   - *Healthy Bearing*: Kurtosis $\approx 3.0$ (Gaussian distribution).

   - *Faulty Bearing (Inner/Outer Race Flake)*: Kurtosis spikes to $6.0 - 12.0$.

3. **Characteristic Bearing Defect Frequencies (FFT Spectral Peaks)**:

   - Ball Pass Frequency Outer Race (BPFO)

   - Ball Pass Frequency Inner Race (BPFI)

   - Fundamental Train Frequency (FTF - Cage fault)



---



### 4. Edge-to-Cloud Python Anomaly Detection Model



```python

import numpy as np

from sklearn.ensemble import IsolationForest



class BearingAnomalyDetector:

    # Detects bearing degradation using engineered statistical features

    

    def __init__(self, contamination_rate: float = 0.02):

        self.model = IsolationForest(contamination=contamination_rate, random_state=42)

        self.is_trained = False



    def train_baseline(self, healthy_feature_matrix: np.ndarray):

        # Trains on known healthy historical vibration runs

        self.model.fit(healthy_feature_matrix)

        self.is_trained = True



    def evaluate_telemetry(self, current_features: np.ndarray) -> dict:

        # Evaluates current feature vector: [RMS, Peak, Kurtosis, CrestFactor, Temp]

        if not self.is_trained:

            raise RuntimeError("Model must be trained on baseline data first.")

        

        # Predict: 1 for normal, -1 for anomaly

        prediction = self.model.predict(current_features.reshape(1, -1))[0]

        anomaly_score = self.model.decision_function(current_features.reshape(1, -1))[0]

        

        return {

            "is_anomaly": True if prediction == -1 else False,

            "anomaly_score": float(anomaly_score),

            "severity": "CRITICAL" if anomaly_score < -0.15 else ("WARNING" if prediction == -1 else "HEALTHY")

        }

```



#### Consulting Business Impact:

- **Zero Unplanned Catastrophic Seizures**: In Month 4, the model detected an outer race bearing degradation (Kurtosis rose from 3.1 to 7.8) 18 days before expected physical seizure.

- **Scheduled Maintenance Execution**: Maintenance was scheduled during a planned Sunday changeover window, avoiding €320,000 in unscheduled downtime.

- **Overall Plant MTBF Extended by 34%**.

