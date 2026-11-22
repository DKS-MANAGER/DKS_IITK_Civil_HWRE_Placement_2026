# Concrete Cube Test Statistical Analyzer & QA/QC Dashboard
# Practical Exercise 4: 100-Pour Statistical Evaluation under IS 456 Clause 15

import math

# Synthetic dataset of 100 consecutive M35 structural concrete pours
# (Simulated 28-day compressive strengths in MPa)
base_strengths = [
    39.2, 38.5, 41.0, 36.8, 42.1, 37.9, 39.5, 40.2, 38.8, 43.5,
    37.2, 39.0, 40.5, 41.8, 38.2, 36.5, 39.8, 42.0, 40.1, 38.9,
    44.0, 39.6, 38.1, 37.5, 40.8, 41.2, 39.1, 38.0, 42.5, 40.0,
    36.9, 38.4, 41.5, 39.7, 40.3, 38.6, 42.8, 39.4, 37.8, 41.1,
    38.7, 40.6, 43.0, 39.0, 37.4, 31.5, 38.2, 40.0, 41.7, 39.3, # Note: Pour 46 = 31.5 (Failure!)
    38.9, 40.4, 42.2, 39.8, 37.6, 41.3, 38.5, 39.9, 43.1, 40.7,
    38.1, 39.5, 41.9, 37.3, 40.2, 42.6, 38.8, 39.2, 41.0, 38.4,
    43.8, 40.1, 37.7, 39.4, 41.6, 38.3, 40.5, 42.1, 39.6, 38.0,
    41.4, 38.7, 40.9, 43.2, 39.1, 37.5, 40.3, 42.4, 38.6, 39.8,
    41.2, 38.9, 40.7, 42.0, 39.5, 37.8, 41.8, 40.4, 38.2, 42.7
]

f_ck = 35.0
n = len(base_strengths)
mean_f = sum(base_strengths) / n
variance = sum((x - mean_f)**2 for x in base_strengths) / (n - 1)
std_dev = math.sqrt(variance)
target_mean = f_ck + 1.65 * std_dev

print("="*80)
print(f"CONCRETE CUBE QA/QC STATISTICAL DASHBOARD (M35 GRADE, {n} POURS)")
print("="*80)
print(f"Total Pour Batches Tested:             {n}")
print(f"Characteristic Strength (f_ck):        {f_ck:.2f} MPa")
print(f"Mean Compressive Strength:             {mean_f:.2f} MPa")
print(f"Standard Deviation (sigma):            {std_dev:.2f} MPa")
print(f"Coefficient of Variation (CoV):        {(std_dev/mean_f)*100:.2f}%")
print(f"Target Mean Strength (f_ck + 1.65*s):  {target_mean:.2f} MPa")
print("-" * 80)

# IS 456 cl 15.4 Acceptance Testing
individual_failures = []
moving_avg_failures = []

for i, val in enumerate(base_strengths, 1):
    # Rule 1: Individual sample must be >= f_ck - 3 N/mm2 = 32.0 MPa
    if val < (f_ck - 3.0):
        individual_failures.append((i, val))

for i in range(len(base_strengths) - 3):
    window = base_strengths[i:i+4]
    avg_win = sum(window) / 4.0
    req_mean = max(f_ck + 0.825 * std_dev, f_ck + 3.0)
    if avg_win < req_mean:
        moving_avg_failures.append((i+1, i+4, avg_win, req_mean))

print(f"IS 456 Acceptance Criterion 1 (Individual >= {f_ck - 3.0:.1f} MPa):")
if individual_failures:
    for pour, val in individual_failures:
        print(f"  [NCR LOGGED] Pour #{pour}: Measured {val:.1f} MPa (< {f_ck - 3.0:.1f} MPa threshold) -> FAILED!")
else:
    print("  [ALL PASSED] Zero individual failures.")

print(f"\nIS 456 Acceptance Criterion 2 (4-Consecutive Mean >= {max(f_ck + 0.825*std_dev, f_ck + 3.0):.2f} MPa):")
if moving_avg_failures:
    for start, end, avg, req in moving_avg_failures:
        print(f"  [NCR LOGGED] Pours #{start}-#{end}: 4-Sample Avg = {avg:.2f} MPa (Required >= {req:.2f} MPa) -> FAILED!")
else:
    print("  [ALL PASSED] All 4-consecutive moving averages meet acceptance criteria.")
print("="*80)
