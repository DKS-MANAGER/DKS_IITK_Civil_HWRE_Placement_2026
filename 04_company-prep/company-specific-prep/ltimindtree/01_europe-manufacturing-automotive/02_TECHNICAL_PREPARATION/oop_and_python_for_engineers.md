# Object-Oriented Programming (OOP) & Python for Industrial Engineers

## Core OOP Pillars, Python Architecture & Manufacturing Data Manipulation



---



### 1. The 4 Pillars of Object-Oriented Programming (OOP)



In enterprise software engineering, OOP provides the modular foundation for modeling complex physical manufacturing assets.



```

+---------------------------------------------------------------------------------------------------+

|                                  THE 4 PILLARS OF OOP IN PYTHON                                    |

+---------------------+-----------------------------------------------------------------------------+

| Pillar              | Manufacturing Engineering Analogy                                           |

+---------------------+-----------------------------------------------------------------------------+

| 1. Encapsulation    | A robotic tool hides its internal motor windings and control registers,     |

|                     | exposing only a clean public interface: `tighten_bolt(target_torque)`.     |

+---------------------+-----------------------------------------------------------------------------+

| 2. Abstraction      | An abstract `ManufacturingMachine` defines mandatory interfaces             |

|                     | (`start()`, `stop()`, `calculate_oee()`) without prescribing internal mechanics.|

+---------------------+-----------------------------------------------------------------------------+

| 3. Inheritance      | A specialized `StampingPress` and `PaintRobot` inherit shared properties    |

|                     | (`asset_id`, `operating_hours`, `status`) from the base `Machine` class.   |

+---------------------+-----------------------------------------------------------------------------+

| 4. Polymorphism     | Calling `.perform_maintenance()` behaves differently on a welding robot     |

|                     | (dresses electrodes) vs. a paint gun (flushes purge solvent).               |

+---------------------+-----------------------------------------------------------------------------+

```



---



### 2. Production-Grade Python OOP Implementation



The following complete, executable Python code models an automotive shop floor with inheritance, properties, exception handling, and polymorphic methods:



```python

from abc import ABC, abstractmethod

from datetime import datetime

from typing import List, Optional



class MachineDefectException(Exception):

    # Raised when telemetry exceeds safety thresholds

    pass



class ManufacturingAsset(ABC):

    # Abstract Base Class representing any shop-floor asset

    

    def __init__(self, asset_id: str, line_id: str, rated_speed_ppm: float):

        self._asset_id: str = asset_id

        self._line_id: str = line_id

        self._rated_speed_ppm: float = rated_speed_ppm  # Parts per minute

        self._status: str = "OFFLINE"

        self._total_produced: int = 0

        self._scrap_produced: int = 0

        self._operating_seconds: float = 0.0



    @property

    def asset_id(self) -> str:

        return self._asset_id



    @property

    def status(self) -> str:

        return self._status



    @status.setter

    def status(self, new_status: str):

        allowed = {"OFFLINE", "RUNNING", "IDLE", "MAINTENANCE", "FAULTED"}

        if new_status.upper() not in allowed:

            raise ValueError(f"Invalid status: {new_status}. Allowed: {allowed}")

        self._status = new_status.upper()



    def record_production(self, parts_produced: int, scrap: int, run_time_sec: float):

        # Records a production batch and updates counters

        if scrap > parts_produced:

            raise ValueError("Scrap count cannot exceed total parts produced.")

        self._total_produced += parts_produced

        self._scrap_produced += scrap

        self._operating_seconds += run_time_sec



    def compute_quality_rate(self) -> float:

        # Returns Quality ratio: Good Parts / Total Parts

        if self._total_produced == 0:

            return 1.0

        good_parts = self._total_produced - self._scrap_produced

        return good_parts / self._total_produced



    @abstractmethod

    def perform_safety_check(self) -> bool:

        # Every specific machine must implement its own safety check logic

        pass





class RoboticWelder(ManufacturingAsset):

    # Represents a 6-axis Spot Welding Robot in Body-in-White

    

    def __init__(self, asset_id: str, line_id: str, electrode_wear_max: int = 5000):

        super().__init__(asset_id, line_id, rated_speed_ppm=2.5)

        self.electrode_wear_max = electrode_wear_max

        self.current_spot_count = 0

        self.tip_temperature_celsius = 25.0



    def weld_spot(self, temperature_c: float) -> bool:

        # Simulates a spot weld with telemetry verification

        self.tip_temperature_celsius = temperature_c

        if temperature_c > 450.0:

            self.status = "FAULTED"

            raise MachineDefectException(

                f"Asset {self.asset_id} thermal overload: {temperature_c} °C exceeds 450 °C!"

            )

        self.current_spot_count += 1

        return True



    def perform_safety_check(self) -> bool:

        # Polymorphic safety check implementation

        if self.current_spot_count >= self.electrode_wear_max:

            print(f"[{self.asset_id}] ALERT: Electrode replacement required.")

            return False

        if self.tip_temperature_celsius > 350.0:

            print(f"[{self.asset_id}] WARNING: Tip temperature elevated.")

            return False

        return True





# Execution & Verification Demo

if __name__ == "__main__":

    robot = RoboticWelder("ROB-BIW-104", "LINE-BIW-01")

    robot.status = "RUNNING"

    robot.record_production(parts_produced=100, scrap=2, run_time_sec=2400.0)

    

    print(f"Robot ID: {robot.asset_id}")

    print(f"Quality Rate: {robot.compute_quality_rate() * 100:.2f}%")

    print(f"Safety Check Pass: {robot.perform_safety_check()}")

```



---



### 3. Industrial Data Manipulation with NumPy & Pandas



Automotive telemetry data streams arrive as high-volume time-series. The following real-world snippet demonstrates loading, cleaning, anomaly filtering, and computing station cycle time statistics:



```python

import numpy as np

import pandas as pd



# 1. Create simulated shop-floor telemetry dataframe

np.random.seed(42)

records = 1000



data = {

    'timestamp': pd.date_range(start='2026-11-01 06:00:00', periods=records, freq='30s'),

    'station_id': np.random.choice(['ST_10_PRESS', 'ST_20_BIW', 'ST_30_PAINT', 'ST_40_FINAL'], size=records),

    'cycle_time_sec': np.random.normal(loc=55.0, scale=4.5, size=records),

    'hydraulic_pressure_bar': np.random.normal(loc=180.0, scale=12.0, size=records),

    'defect_flag': np.random.choice([0, 1], p=[0.96, 0.04], size=records)

}



df = pd.DataFrame(data)



# Inject simulated sensor anomaly (nulls and extreme spikes)

df.loc[15:18, 'cycle_time_sec'] = np.nan

df.loc[50, 'hydraulic_pressure_bar'] = 999.0  # Sensor malfunction spike



# 2. Production Cleaning Pipeline

# Impute missing cycle times using rolling median

df['cycle_time_sec'] = df['cycle_time_sec'].fillna(

    df.groupby('station_id')['cycle_time_sec'].transform('median')

)



# Filter physical pressure anomalies (Valid range: 100 to 250 bar)

df['valid_pressure'] = df['hydraulic_pressure_bar'].apply(

    lambda p: p if 100.0 <= p <= 250.0 else np.nan

)

df['valid_pressure'] = df['valid_pressure'].ffill()



# 3. Aggregations: Station Performance Metrics

summary = df.groupby('station_id').agg(

    total_parts=('cycle_time_sec', 'count'),

    mean_cycle_time=('cycle_time_sec', 'mean'),

    std_cycle_time=('cycle_time_sec', 'std'),

    total_defects=('defect_flag', 'sum'),

    mean_pressure=('valid_pressure', 'mean')

).reset_index()



summary['defect_rate_pct'] = (summary['total_defects'] / summary['total_parts']) * 100.0

print(summary.round(2))

```

