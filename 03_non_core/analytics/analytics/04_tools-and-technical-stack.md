# 04. Analytics: Tools, Technical Stack & Computational Methods

> **Scope:** Production Python analytics stack, Statsmodels diagnostics, Scipy hypothesis testing, and advanced analytical SQL.
> **Verified Environment:** Python 3.10+, NumPy 1.24+, Pandas 2.0+, Scikit-learn 1.3+, Statsmodels 0.14+.
> **Standard References:** Official Documentation [DOC-001] to [DOC-007].

---

## 1. Production Python Computational Patterns

### 1.1 Statistical Hypothesis Testing & Diagnostics (`scipy.stats` & `statsmodels`)

```python
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm
from statsmodels.stats.diagnostic import het_breuschpagan
from statsmodels.stats.outliers_influence import variance_inflation_factor

# 1. Independent Two-Sample Welch's t-test (unequal variances)
def run_ab_test(control_metrics, treatment_metrics, alpha=0.05):
    t_stat, p_val = stats.ttest_ind(treatment_metrics, control_metrics, equal_var=False)
    diff = np.mean(treatment_metrics) - np.mean(control_metrics)
    se = np.sqrt(np.var(control_metrics, ddof=1)/len(control_metrics) + 
                 np.var(treatment_metrics, ddof=1)/len(treatment_metrics))
    ci_low = diff - stats.t.ppf(1 - alpha/2, df=len(control_metrics)+len(treatment_metrics)-2) * se
    ci_high = diff + stats.t.ppf(1 - alpha/2, df=len(control_metrics)+len(treatment_metrics)-2) * se
    return {"mean_diff": diff, "p_value": p_val, "ci_95": (ci_low, ci_high), "significant": p_val < alpha}

# 2. Linear Regression Diagnostics (OLS, VIF, Heteroskedasticity)
def evaluate_ols_diagnostics(X, y):
    X_const = sm.add_constant(X)
    model = sm.OLS(y, X_const).fit()
    
    # Multicollinearity Check: VIF
    vif_data = pd.DataFrame()
    vif_data["feature"] = X_const.columns
    vif_data["VIF"] = [variance_inflation_factor(X_const.values, i) for i in range(X_const.shape[1])]
    
    # Heteroskedasticity Check: Breusch-Pagan Test
    _, bp_pvalue, _, _ = het_breuschpagan(model.resid, X_const)
    
    return {
        "summary": model.summary(),
        "vif": vif_data,
        "heteroskedasticity_p": bp_pvalue,  # p < 0.05 indicates heteroskedasticity
        "model_params": model.params
    }
```

### 1.2 CUPED Implementation in Pandas

```python
def apply_cuped(df, metric_col, covariate_col, variant_col):
    """
    df: DataFrame containing experiment users
    metric_col: Post-experiment metric (Y)
    covariate_col: Pre-experiment metric (X)
    variant_col: 0 for Control, 1 for Treatment
    """
    cov_xy = df[[metric_col, covariate_col]].cov().iloc[0, 1]
    var_x = df[covariate_col].var()
    theta = cov_xy / var_x
    
    mean_x = df[covariate_col].mean()
    df["metric_cuped"] = df[metric_col] - theta * (df[covariate_col] - mean_x)
    
    # Calculate variance reduction percentage
    orig_var = df[metric_col].var()
    cuped_var = df["metric_cuped"].var()
    pct_reduction = (1 - cuped_var / orig_var) * 100
    
    return df, pct_reduction
```

---

## 2. Advanced Analytical SQL for Analytics Consultants

All queries adhere to PostgreSQL 15+ standards.

### 2.1 Retention Cohort Matrix Analysis
```sql
WITH user_first_activity AS (
    SELECT 
        user_id,
        DATE_TRUNC('month', MIN(activity_date)) AS cohort_month
    FROM user_activities
    GROUP BY user_id
),
activity_periods AS (
    SELECT 
        a.user_id,
        u.cohort_month,
        DATE_TRUNC('month', a.activity_date) AS activity_month,
        (EXTRACT(YEAR FROM a.activity_date) - EXTRACT(YEAR FROM u.cohort_month)) * 12 +
        (EXTRACT(MONTH FROM a.activity_date) - EXTRACT(MONTH FROM u.cohort_month)) AS period_number
    FROM user_activities a
    JOIN user_first_activity u ON a.user_id = u.user_id
),
cohort_sizes AS (
    SELECT cohort_month, COUNT(DISTINCT user_id) AS cohort_size
    FROM user_first_activity
    GROUP BY cohort_month
)
SELECT 
    p.cohort_month,
    s.cohort_size,
    p.period_number,
    COUNT(DISTINCT p.user_id) AS active_users,
    ROUND(COUNT(DISTINCT p.user_id)::NUMERIC / s.cohort_size * 100.0, 2) AS retention_rate_pct
FROM activity_periods p
JOIN cohort_sizes s ON p.cohort_month = s.cohort_month
GROUP BY p.cohort_month, s.cohort_size, p.period_number
ORDER BY p.cohort_month, p.period_number;
```

### 2.2 User Funnel Drop-off Analysis with Window Functions
```sql
WITH funnel_steps AS (
    SELECT 
        user_id,
        session_id,
        MAX(CASE WHEN step_name = 'home_page' THEN 1 ELSE 0 END) AS step_1_home,
        MAX(CASE WHEN step_name = 'product_detail' THEN 1 ELSE 0 END) AS step_2_detail,
        MAX(CASE WHEN step_name = 'add_to_cart' THEN 1 ELSE 0 END) AS step_3_cart,
        MAX(CASE WHEN step_name = 'checkout_init' THEN 1 ELSE 0 END) AS step_4_checkout,
        MAX(CASE WHEN step_name = 'purchase_complete' THEN 1 ELSE 0 END) AS step_5_purchase
    FROM web_events
    WHERE event_timestamp >= CURRENT_DATE - INTERVAL '30 days'
    GROUP BY user_id, session_id
)
SELECT 
    COUNT(*) AS total_sessions,
    SUM(step_1_home) AS s1_home_count,
    SUM(step_2_detail) AS s2_detail_count,
    ROUND(SUM(step_2_detail)::NUMERIC / NULLIF(SUM(step_1_home), 0) * 100.0, 2) AS s1_to_s2_pct,
    SUM(step_3_cart) AS s3_cart_count,
    ROUND(SUM(step_3_cart)::NUMERIC / NULLIF(SUM(step_2_detail), 0) * 100.0, 2) AS s2_to_s3_pct,
    SUM(step_4_checkout) AS s4_checkout_count,
    ROUND(SUM(step_4_checkout)::NUMERIC / NULLIF(SUM(step_3_cart), 0) * 100.0, 2) AS s3_to_s4_pct,
    SUM(step_5_purchase) AS s5_purchase_count,
    ROUND(SUM(step_5_purchase)::NUMERIC / NULLIF(SUM(step_4_checkout), 0) * 100.0, 2) AS s4_to_s5_pct
FROM funnel_steps;
```
