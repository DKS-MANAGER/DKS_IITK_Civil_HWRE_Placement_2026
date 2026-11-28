# Research Data Analytics & Computational Python

> **Module 09: Data Analytics and Computational Tools**  
> **Target Role:** Management Trainee (R&T)  
> **Toolkit:** Python (NumPy, SciPy, Pandas, Matplotlib, Scikit-learn)  
> **Focus:** Experimental data processing, regression modeling, statistical hypothesis testing, and mechanical property prediction  
> **Evidence Level:** Computational Data Science `[CODE & EXECUTABLE EXERCISES]`

---

## 1. Statistical Modeling & Property Prediction in Steel R&D

Industrial research involves modeling complex non-linear relationships between chemical composition, thermal processing parameters, and resulting mechanical properties:

```python
# Illustrative Python Workflow for Steel Tensile Property Prediction
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error

# Synthetic Dataset: Micro-alloyed Steel Compositions and Yield Strength
# Yield Strength modeled on modified Hall-Petch / Pickering empirical formulation:
# YS = 54 + 32(%Mn) + 84(%Si) + 678(%P) + 11(%d^-0.5) + Orowan(Nb, Ti)
np.random.seed(42)
n_samples = 100

data = {
    'Carbon_wt': np.random.uniform(0.04, 0.18, n_samples),
    'Manganese_wt': np.random.uniform(0.80, 1.60, n_samples),
    'Silicon_wt': np.random.uniform(0.15, 0.45, n_samples),
    'Niobium_wt': np.random.uniform(0.01, 0.06, n_samples),
    'Grain_Size_d_um': np.random.uniform(3.0, 15.0, n_samples),
    'Cooling_Rate_C_s': np.random.uniform(10.0, 60.0, n_samples)
}

df = pd.DataFrame(data)

# Calculate Synthetic Yield Strength (MPa) with realistic experimental noise
df['Yield_Strength_MPa'] = (
    85.0 + 
    420.0 * df['Carbon_wt'] + 
    45.0 * df['Manganese_wt'] + 
    75.0 * df['Silicon_wt'] + 
    1200.0 * df['Niobium_wt'] + 
    18.5 / np.sqrt(df['Grain_Size_d_um'] * 1e-3) + 
    2.5 * df['Cooling_Rate_C_s'] + 
    np.random.normal(0, 12.0, n_samples)
)

print("Tata Steel R&T Synthetic Dataset Shape:", df.shape)
print("Mean Yield Strength:", round(df['Yield_Strength_MPa'].mean(), 1), "MPa")
```

---

## 2. Experimental Data Cleaning & Uncertainty Analysis

In laboratory characterization, experimental measurements contain stochastic noise and systematic errors:
- **Outlier Rejection (Grubbs' Test / Z-Score):**
  $$Z = \frac{|x_i - \bar{x}|}{s}$$
  If $Z > 3.0$, the data point is evaluated for specimen misalignment, surface scratch defects, or testing artifact.
- **Combined Measurement Uncertainty (GUM Framework):**
  $$u_c(y) = \sqrt{\sum \left( \frac{\partial f}{\partial x_i} \right)^2 u^2(x_i)}$$
  Ensures that published research papers and patent claims maintain rigorous error bars.
