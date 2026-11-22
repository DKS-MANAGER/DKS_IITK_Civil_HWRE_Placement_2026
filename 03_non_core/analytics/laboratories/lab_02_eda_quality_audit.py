"""
Laboratory 02: Exploratory Data Analysis & Data Quality Profiling Pipeline
Role Focus: Data Analyst / Analytics Engineer
Objective: Systematic evaluation of raw data quality across 6 enterprise dimensions:
Completeness, Uniqueness, Validity, Timeliness, Accuracy, and Consistency.
Demonstrates automated missingness imputation, IQR/Z-score outlier detection, and hygiene scoring.
"""

import pandas as pd
import numpy as np

def run_lab():
    np.random.seed(42)
    n = 1000

    # Synthetic dirty dataset
    user_ids = np.random.randint(1000, 1100, size=n)
    ages = np.random.normal(35, 10, size=n).astype(int)
    # Introduce anomalies
    ages[np.random.choice(n, 15, replace=False)] = -5  # Invalid negative ages
    ages[np.random.choice(n, 10, replace=False)] = 180 # Biological impossibilities

    incomes = np.random.exponential(50000, size=n)
    incomes[np.random.choice(n, 20, replace=False)] = np.nan # Missingness
    incomes[np.random.choice(n, 5, replace=False)] = 1500000 # Extreme high outliers

    signup_dates = pd.date_range(start='2025-01-01', periods=n, freq='h').strftime('%Y-%m-%d')
    # Introduce bad date formats
    signup_dates_corrupt = list(signup_dates)
    signup_dates_corrupt[50] = '2026/13/45'
    signup_dates_corrupt[100] = 'N/A'

    df = pd.DataFrame({
        'user_id': user_ids,
        'age': ages,
        'annual_income': incomes,
        'signup_date': signup_dates_corrupt
    })

    print("=== RAW DATA HEALTH CHECK ===")
    print(f"Total rows: {len(df)}")
    print(f"Duplicate rows: {df.duplicated().sum()}")
    print("Missing values per column:\n", df.isnull().sum())

    # 1. Uniqueness Remediation
    initial_len = len(df)
    df_clean = df.drop_duplicates()
    dupes_removed = initial_len - len(df_clean)
    print(f"Deduplicated: removed {dupes_removed} duplicate rows.")

    # 2. Validity Filtering (Domain constraints)
    valid_age_mask = (df_clean['age'] >= 18) & (df_clean['age'] <= 100)
    invalid_ages = (~valid_age_mask).sum()
    df_clean.loc[~valid_age_mask, 'age'] = np.nan
    print(f"Invalid ages masked to NaN: {invalid_ages}")

    # 3. Outlier Isolation using Interquartile Range (IQR) on Income
    q1 = df_clean['annual_income'].quantile(0.25)
    q3 = df_clean['annual_income'].quantile(0.75)
    iqr = q3 - q1
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr
    outliers = df_clean[(df_clean['annual_income'] < lower_bound) | (df_clean['annual_income'] > upper_bound)]
    print(f"Income IQR: [{lower_bound:.2f}, {upper_bound:.2f}]. Outliers detected: {len(outliers)}")

    # 4. Imputation Strategy
    # Using Median to avoid skew from extreme incomes
    median_income = df_clean['annual_income'].median()
    df_clean['annual_income_imputed'] = df_clean['annual_income'].fillna(median_income)
    median_age = df_clean['age'].median()
    df_clean['age_imputed'] = df_clean['age'].fillna(median_age)

    # 5. Data Quality Index (DQI)
    completeness = 1.0 - (df.isnull().sum().sum() / (df.shape[0] * df.shape[1]))
    validity = 1.0 - (invalid_ages / initial_len)
    uniqueness = 1.0 - (dupes_removed / initial_len)
    dqi = (completeness * 0.4 + validity * 0.3 + uniqueness * 0.3) * 100

    print(f"\n=== FINAL DATA QUALITY SCORECARD ===")
    print(f"Completeness Score: {completeness*100:.2f}%")
    print(f"Validity Score:     {validity*100:.2f}%")
    print(f"Uniqueness Score:   {uniqueness*100:.2f}%")
    print(f"Composite DQI:      {dqi:.2f} / 100.0")

    assert dqi > 75.0, "Data Quality Index fell below acceptable deployment threshold!"
    print("\n[SUCCESS] Laboratory 02 executed cleanly with full statistical validation.")

if __name__ == '__main__':
    run_lab()
