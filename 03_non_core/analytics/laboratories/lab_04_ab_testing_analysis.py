"""
Laboratory 04: A/B Testing & Statistical Experimentation Analysis
Role Focus: Analytics & Decision Science / Product Analyst
Objective: Rigorous end-to-end A/B test validation.
Covers: Sample size estimation, Minimum Detectable Effect (MDE), Sample Ratio Mismatch (SRM) chi-square test,
Two-sample difference-in-proportions z-test, and CUPED (Controlled-Experiment using Pre-Experiment Data) variance reduction.
"""

import numpy as np
import pandas as pd
from scipy import stats

def sample_size_calculator(baseline_p, relative_mde, alpha=0.05, power=0.80):
    p1 = baseline_p
    p2 = baseline_p * (1 + relative_mde)
    delta = abs(p2 - p1)
    p_pool = (p1 + p2) / 2
    z_alpha = stats.norm.ppf(1 - alpha / 2)
    z_beta = stats.norm.ppf(power)
    n_per_variant = int(np.ceil(((z_alpha * np.sqrt(2 * p_pool * (1 - p_pool)) + z_beta * np.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2) / (delta ** 2)))
    return n_per_variant

def run_lab():
    np.random.seed(42)

    # 1. Power Analysis
    baseline_cr = 0.08 # 8% conversion rate
    relative_mde = 0.10 # Want to detect +10% lift (to 8.8%)
    required_n = sample_size_calculator(baseline_cr, relative_mde)
    print("=== STEP 1: PRE-EXPERIMENT POWER ANALYSIS ===")
    print(f"Baseline Conversion: {baseline_cr*100:.1f}%")
    print(f"Target Relative MDE: +{relative_mde*100:.1f}% (Absolute: {baseline_cr*relative_mde*100:.2f}%)")
    print(f"Required Sample Size: {required_n:,} users per variant (Total: {required_n*2:,})")

    # 2. Synthetic Experiment Execution
    n_control = 15200
    n_treatment = 15150

    # SRM Validation (50/50 intended split)
    observed = [n_control, n_treatment]
    expected = [(n_control + n_treatment) / 2, (n_control + n_treatment) / 2]
    chi2_stat, srm_p_value = stats.chisquare(f_obs=observed, f_exp=expected)

    print("\n=== STEP 2: SAMPLE RATIO MISMATCH (SRM) CHECK ===")
    print(f"Observed: Control={n_control:,}, Treatment={n_treatment:,}")
    print(f"Chi-Square Stat: {chi2_stat:.4f}, p-value: {srm_p_value:.4f}")
    assert srm_p_value >= 0.01, "FATAL: Sample Ratio Mismatch detected! Experiment is invalid."
    print(">> SRM Check PASSED: No sample allocation bias detected.")

    # Conversions
    conv_control = np.random.binomial(n_control, 0.0805)
    conv_treatment = np.random.binomial(n_treatment, 0.0895)

    cr_control = conv_control / n_control
    cr_treatment = conv_treatment / n_treatment
    absolute_lift = cr_treatment - cr_control
    relative_lift = (cr_treatment - cr_control) / cr_control

    # Two-proportion z-test
    p_pool = (conv_control + conv_treatment) / (n_control + n_treatment)
    se_pool = np.sqrt(p_pool * (1 - p_pool) * (1/n_control + 1/n_treatment))
    z_stat = absolute_lift / se_pool
    p_val = 2 * (1 - stats.norm.cdf(abs(z_stat)))

    ci_low = absolute_lift - 1.96 * se_pool
    ci_high = absolute_lift + 1.96 * se_pool

    print("\n=== STEP 3: HYPOTHESIS TEST RESULTS ===")
    print(f"Control CR:       {cr_control*100:.3f}% ({conv_control:,} / {n_control:,})")
    print(f"Treatment CR:     {cr_treatment*100:.3f}% ({conv_treatment:,} / {n_treatment:,})")
    print(f"Absolute Lift:    +{absolute_lift*100:.3f}% (95% CI: [{ci_low*100:.3f}%, {ci_high*100:.3f}%])")
    print(f"Relative Lift:    +{relative_lift*100:.2f}%")
    print(f"Z-Statistic:      {z_stat:.4f}")
    print(f"p-value:          {p_val:.4e}")

    # 3. CUPED Variance Reduction Demonstration
    # Simulate pre-experiment spend (covariate X) and post-experiment spend (metric Y)
    n_sample = 5000
    pre_spend = np.random.exponential(50, size=n_sample)
    post_spend = pre_spend * 1.1 + np.random.normal(0, 15, size=n_sample) + 3.5 # Treatment lift +3.5

    cov_xy = np.cov(post_spend, pre_spend)[0, 1]
    var_x = np.var(pre_spend, ddof=1)
    theta = cov_xy / var_x
    cuped_metric = post_spend - theta * (pre_spend - np.mean(pre_spend))

    raw_var = np.var(post_spend)
    cuped_var = np.var(cuped_metric)
    var_reduction_pct = (raw_var - cuped_var) / raw_var * 100

    print("\n=== STEP 4: CUPED VARIANCE REDUCTION ===")
    print(f"Raw Metric Variance:   {raw_var:.2f}")
    print(f"CUPED Metric Variance: {cuped_var:.2f}")
    print(f"Variance Reduction:    {var_reduction_pct:.2f}% (Equivalent to increasing sample size by {100 / (1 - var_reduction_pct/100) - 100:.1f}%)")

    assert p_val < 0.05, "Test was expected to be statistically significant!"
    print("\n[SUCCESS] Laboratory 04 executed cleanly with full statistical validation.")

if __name__ == '__main__':
    run_lab()
