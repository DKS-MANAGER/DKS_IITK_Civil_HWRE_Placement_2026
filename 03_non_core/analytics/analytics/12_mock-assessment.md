# 12. Analytics & Decision Science: Technical Placement Mock Assessment

> **Assessment Type:** Full Timed Practice Mock (`[PREPARATION HEURISTIC]`)  
> **Simulated Duration:** 90 Minutes | **Total Marks:** 100  
> **Target Roles:** Analytics Consultant, Decision Scientist, Machine Learning Analyst, Product Analyst  
> **Core Skills Evaluated:** Probability & Mathematical Statistics, Machine Learning Diagnostics, Advanced SQL Live Querying, and Decision Science Product Analytics.

---

## ⏱️ Assessment Structure & Time Management

| Section | Focus Area | Questions / Tasks | Recommended Time | Marks |
| :---: | :--- | :---: | :---: | :---: |
| **Section 1** | **Probability & Mathematical Statistics** | 5 Numerical Problems | 20 Minutes | 25 Marks |
| **Section 2** | **Machine Learning & Experimentation** | 4 Technical Problems | 20 Minutes | 25 Marks |
| **Section 3** | **SQL Live Querying & Data Transformations** | 3 Practical Queries | 25 Minutes | 25 Marks |
| **Section 4** | **Product Analytics & Decision Science Caselet** | 1 End-to-End Caselet (3 Tasks) | 25 Minutes | 25 Marks |
| **TOTAL** | **Comprehensive Placement Evaluation** | **13 Tasks** | **90 Minutes** | **100 Marks** |

---

## SECTION 1: Probability & Mathematical Statistics (25 Marks)

### Problem 1.1: A/B Testing Sample Size Derivation (5 Marks)
**Problem:** An e-commerce platform has a baseline conversion rate of $p = 5.0\%$. The product team wants to detect an absolute lift of $\Delta = 0.5\%$ (new conversion $5.5\%$) at a 95% confidence level ($\alpha = 0.05 \implies z_{\alpha/2} = 1.96$) and 80% statistical power ($\beta = 0.20 \implies z_{\beta} = 0.84$).  
**Task:** Calculate the required sample size per variant using the standard normal approximation formula:
$$N \approx \frac{(z_{\alpha/2} + z_{\beta})^2 \cdot 2 \cdot p(1-p)}{\Delta^2}$$
Show complete arithmetic steps.

- **Model Solution:**
  1. Numerator factor: $(z_{\alpha/2} + z_{\beta})^2 = (1.96 + 0.84)^2 = (2.80)^2 = 7.84$.
  2. Variance term: $2 \cdot p(1-p) = 2 \cdot 0.05 \cdot 0.95 = 0.095$.
  3. Product: $7.84 \cdot 0.095 = 0.7448$.
  4. Denominator: $\Delta^2 = (0.005)^2 = 0.000025$.
  5. Required sample size per variant:
     $$N \approx \frac{0.7448}{0.000025} = \mathbf{29,792\text{ users per variant (Total: 59,584 users)}}.$$
- **Common Candidate Error:** Using percentage numbers directly (e.g., $0.5$ instead of $0.005$ in the denominator), yielding an answer off by a factor of 10,000.
- **Topic Mapping:** Experimentation, Power Analysis, Hypothesis Testing.

---

### Problem 1.2: Poisson Arrival Process in Ride-Hailing (5 Marks)
**Problem:** A taxi-hailing app receives cancellation events in a central metro hub following a homogeneous Poisson process with mean arrival rate $\lambda = 6$ cancellations per hour.  
**Task:** Calculate the exact probability of observing:
1. Exactly 2 cancellations in a 20-minute operational window.
2. At least 1 cancellation in a 10-minute operational window.

- **Model Solution:**
  1. For a 20-minute window: $t = 20/60 = 1/3\text{ hr}$. The parameter is $\mu = \lambda t = 6 \cdot (1/3) = 2$.
     $$P(X = 2) = \frac{e^{-\mu} \cdot \mu^k}{k!} = \frac{e^{-2} \cdot 2^2}{2!} = 2 e^{-2} \approx 2 \cdot 0.135335 = \mathbf{27.07\%}.$$
  2. For a 10-minute window: $t = 10/60 = 1/6\text{ hr} \implies \mu = 6 \cdot (1/6) = 1$.
     $$P(X \ge 1) = 1 - P(X = 0) = 1 - \frac{e^{-1} \cdot 1^0}{0!} = 1 - e^{-1} \approx 1 - 0.367879 = \mathbf{63.21\%}.$$
- **Common Candidate Error:** Forgetting to scale $\lambda$ by the time interval length $t$, using $\lambda=6$ directly for the 20-minute window.
- **Topic Mapping:** Discrete Distributions, Poisson Processes.

---

### Problem 1.3: Bayes' Theorem in Medical Diagnostics & Fraud (5 Marks)
**Problem:** In a financial payment stream, fraudulent transactions account for 0.1% of all volume ($P(F) = 0.001$). A machine learning fraud detector has a True Positive Rate (Sensitivity) of 98% ($P(+|F) = 0.98$) and a False Positive Rate of 1.0% ($P(+|\neg F) = 0.01$).  
**Task:** Calculate the posterior probability that a transaction is genuinely fraudulent given that the detector triggers a positive alert ($P(F|+)$).

- **Model Solution:**
  By Bayes' Theorem:
  $$P(F|+) = \frac{P(+|F) \cdot P(F)}{P(+|F) \cdot P(F) + P(+|\neg F) \cdot P(\neg F)}$$
  1. True positive numerator: $0.98 \cdot 0.001 = 0.00098$.
  2. False positive term: $0.01 \cdot (1 - 0.001) = 0.01 \cdot 0.999 = 0.00999$.
  3. Total positive alert denominator: $P(+) = 0.00098 + 0.00999 = 0.01097$.
  4. Posterior probability:
     $$P(F|+) = \frac{0.00098}{0.01097} \approx \mathbf{8.93\%}.$$
- **Interpretation:** Despite a 98% sensitive detector, only ~9% of triggered alerts are true fraud because the base rate is extremely rare (Base Rate Fallacy).
- **Topic Mapping:** Conditional Probability, Bayes' Rule, Base Rate Fallacy.

---

### Problem 1.4: Linearity of Expectation & Geometric Distribution (5 Marks)
**Problem:** An analytics team runs an automated coupon campaign where every customer has an independent probability $p = 0.20$ of redeeming a promo voucher.  
**Task:** What is the expected number of customer exposures required before observing the 3rd redemption? State the variance of this distribution.

- **Model Solution:**
  1. Let $X_i$ be the number of trials to achieve the $i$-th success after the $(i-1)$-th success. Each $X_i \sim \text{Geometric}(p)$ with mean $E[X_i] = 1/p$.
  2. By Linearity of Expectation, total trials $T = X_1 + X_2 + X_3$:
     $$E[T] = E[X_1] + E[X_2] + E[X_3] = \frac{1}{p} + \frac{1}{p} + \frac{1}{p} = \frac{3}{0.20} = \mathbf{15\text{ customer exposures}}.$$
  3. Total variance (since trials are independent):
     $$\text{Var}(T) = 3 \cdot \text{Var}(X_1) = 3 \cdot \frac{1-p}{p^2} = 3 \cdot \frac{0.80}{(0.20)^2} = 3 \cdot \frac{0.80}{0.04} = 3 \cdot 20 = \mathbf{60}.$$
- **Topic Mapping:** Random Variables, Linearity of Expectation, Negative Binomial.

---

### Problem 1.5: Law of Total Variance in Hierarchical Risk (5 Marks)
**Problem:** In an insurance portfolio, the number of damage claims $N$ follows a Poisson distribution with mean $\Lambda$, where $\Lambda$ itself varies across customer risk tiers following an Exponential distribution with parameter $\beta = 0.5$ (mean $E[\Lambda] = 2$). Each claim has a fixed payout of $C = \$1,000$.  
**Task:** Calculate the total variance of the payout claim count $\text{Var}(N)$ using Eve's Law (Law of Total Variance):
$$\text{Var}(N) = E[\text{Var}(N|\Lambda)] + \text{Var}(E[N|\Lambda])$$

- **Model Solution:**
  1. Given $\Lambda$, $N|\Lambda \sim \text{Poisson}(\Lambda) \implies E[N|\Lambda] = \Lambda$ and $\text{Var}(N|\Lambda] = \Lambda$.
  2. First term: $E[\text{Var}(N|\Lambda)] = E[\Lambda] = 2$.
  3. Second term: $\text{Var}(E[N|\Lambda]) = \text{Var}(\Lambda) = (1/\beta)^2 = 2^2 = 4$.
  4. Total variance:
     $$\text{Var}(N) = 2 + 4 = \mathbf{6}.$$
  5. The claim count exhibits overdispersion ($\text{Var}(N) = 6 > E[N] = 2$) due to latent customer heterogeneity.
- **Topic Mapping:** Law of Total Variance, Conditional Expectation.

---

## SECTION 2: Machine Learning & Experimentation (25 Marks)

### Problem 2.1: ROC-AUC vs PR-AUC in Imbalanced Regimes (7 Marks)
**Context:** A data scientist evaluates two predictive maintenance models on an infrastructure dataset with 10,000 assets, where only 200 are defective (2% prevalence).
- Model A: $\text{ROC-AUC} = 0.96$, $\text{PR-AUC} = 0.42$.
- Model B: $\text{ROC-AUC} = 0.91$, $\text{PR-AUC} = 0.74$.

**Task:**
1. Explain mathematically why Model A achieves a very high ROC-AUC despite a poor PR-AUC.
2. In a scenario where inspection capacity is limited to inspecting only 300 assets per month, which model must the operations director deploy? Justify with precision metrics.

- **Model Solution:**
  1. $\text{ROC-AUC}$ plots True Positive Rate ($TPR = \frac{TP}{200}$) against False Positive Rate ($FPR = \frac{FP}{9800}$). Because the True Negative denominator ($9,800$) is 49 times larger than the positive class, even if Model A produces $196$ False Positives, $FPR = \frac{196}{9800} = 0.02$ (a tiny 2%). On the ROC curve, this looks outstanding. However, on the PR curve, Precision $= \frac{TP}{TP + FP} = \frac{100}{100 + 196} \approx 33.8\%$, collapsing PR-AUC to $0.42$.
  2. The director must deploy **Model B**. With a fixed capacity of 300 inspections, the priority is high precision at the top of the ranked list (Top-$K$ triage). Model B's PR-AUC of 0.74 guarantees that the top 300 flagged assets will contain a far higher proportion of genuine defects, avoiding wasted field crew dispatches.
- **Topic Mapping:** Classification Metrics, Class Imbalance, Precision-Recall.

---

### Problem 2.2: XGBoost Regularization & Loss Math (6 Marks)
**Task:**
1. State the regularized objective function minimized by XGBoost at boosting step $t$.
2. Explain the distinct mathematical roles of the hyper-parameters $\lambda$ ($L_2$ regularization) and $\gamma$ (minimum split loss reduction).

- **Model Solution:**
  1. Objective function:
     $$\mathcal{L}^{(t)} \approx \sum_{i=1}^n \left[ g_i f_t(x_i) + \frac{1}{2} h_i f_t^2(x_i) \right] + \Omega(f_t)$$
     where $g_i = \partial_{\hat{y}^{(t-1)}} l(y_i, \hat{y}^{(t-1)})$ and $h_i = \partial^2_{\hat{y}^{(t-1)}} l(y_i, \hat{y}^{(t-1)})$, and $\Omega(f) = \gamma T + \frac{1}{2} \lambda \sum_{j=1}^T w_j^2$.
  2. $\lambda$ shrinks the optimal leaf weights: $w_j^* = -\frac{\sum_{i \in I_j} g_i}{\sum_{i \in I_j} h_i + \lambda}$, preventing extreme prediction values in leaves with low sample counts.
  3. $\gamma$ serves as a pruning threshold: a tree node is split only if the Gain exceeds $\gamma$. If $\text{Gain} < \gamma$, the split is discarded, controlling tree complexity.
- **Topic Mapping:** Gradient Boosting, Optimization, Regularization.

---

### Problem 2.3: CUPED Variance Reduction Mechanics (6 Marks)
**Task:**
1. Write the mathematical formulation of the CUPED adjusted metric $Y_{\text{CUPED}}$.
2. Prove that the optimal parameter $\theta^*$ that minimizes the variance of $Y_{\text{CUPED}}$ is $\theta^* = \frac{\text{Cov}(Y, X)}{\text{Var}(X)}$, and show the resulting variance reduction formula.

- **Model Solution:**
  1. $Y_{\text{CUPED}} = Y - \theta (X - E[X])$, where $X$ is a pre-experiment covariate unaffected by the treatment.
  2. Taking variance:
     $$\text{Var}(Y_{\text{CUPED}}) = \text{Var}(Y) + \theta^2 \text{Var}(X) - 2 \theta \text{Cov}(Y, X)$$
     To find the minimum, take the derivative with respect to $\theta$ and set to 0:
     $$\frac{d}{d\theta} \text{Var}(Y_{\text{CUPED}}) = 2 \theta \text{Var}(X) - 2 \text{Cov}(Y, X) = 0 \implies \mathbf{\theta^* = \frac{\text{Cov}(Y, X)}{\text{Var}(X)}}.$$
  3. Substituting $\theta^*$ back:
     $$\text{Var}(Y_{\text{CUPED}}) = \text{Var}(Y) - \frac{\text{Cov}(Y, X)^2}{\text{Var}(X)} = \mathbf{\text{Var}(Y) \cdot (1 - \rho^2)}$$
     where $\rho = \text{Corr}(Y, X)$. If $\rho = 0.8$, variance is reduced by $1 - (0.8)^2 = 36\%$, equivalent to increasing sample size by 56%.
- **Topic Mapping:** A/B Testing, Variance Reduction, Causal Inference.

---

### Problem 2.4: Time-Series Stationarity & Ljung-Box Test (6 Marks)
**Task:**
1. Define the null and alternative hypotheses of the Ljung-Box Q-test when applied to the residuals of an ARIMA model.
2. If the Ljung-Box test yields a test statistic $Q = 28.4$ with $p\text{-value} = 0.002$ at 12 lags, what does this indicate about the ARIMA model, and what corrective action is required?

- **Model Solution:**
  1. $H_0$: The first $m$ autocorrelations of the residuals are zero ($\rho_1 = \dots = \rho_m = 0$; residuals are uncorrelated white noise).  
     $H_1$: At least one autocorrelation is non-zero (serial correlation remains).
  2. Because $p = 0.002 < 0.05$, we reject $H_0$. This proves that the model failed to capture significant serial dependence in the data, leaving predictable structure in the residuals.
  3. Corrective action: Inspect ACF and PACF residual plots to add additional autoregressive ($p$) or moving average ($q$) terms, or introduce seasonal orders $(P, D, Q)_s$.
- **Topic Mapping:** Time-Series Diagnostics, Residual Analysis.

---

## SECTION 3: Advanced SQL Live Querying (25 Marks)

### Problem 3.1: Consecutive Inactive Days (Gaps & Islands) (9 Marks)
**Table Schema:** `user_daily_activity(user_id INT, activity_date DATE, sessions_count INT)`  
*Grain:* One row per user per day on which they logged in.  
**Task:** Write a standard SQL query to identify all users who experienced a consecutive streak of $\ge 7$ active login days during October 2026, displaying `user_id`, `streak_start_date`, `streak_end_date`, and `total_active_days`.

- **Model Solution:**
```sql
WITH ActivityGroups AS (
    SELECT 
        user_id,
        activity_date,
        activity_date - (ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY activity_date) * INTERVAL '1 day') AS grp
    FROM user_daily_activity
    WHERE activity_date >= '2026-10-01' AND activity_date < '2026-11-01'
),
Streaks AS (
    SELECT 
        user_id,
        MIN(activity_date) AS streak_start_date,
        MAX(activity_date) AS streak_end_date,
        COUNT(*) AS total_active_days
    FROM ActivityGroups
    GROUP BY user_id, grp
)
SELECT user_id, streak_start_date, streak_end_date, total_active_days
FROM Streaks
WHERE total_active_days >= 7
ORDER BY total_active_days DESC, user_id;
```
- **Topic Mapping:** Window Functions, Gaps-and-Islands, Date Arithmetic.

---

### Problem 3.2: Trailing 7-Day Moving Average & Growth Velocity (8 Marks)
**Table Schema:** `daily_transactions(transaction_date DATE, amount DECIMAL(12,2))`  
*Assumption:* Multiple transactions occur per day.  
**Task:** Write a SQL query to calculate:
1. Total daily gross revenue.
2. Trailing 7-day moving average of daily revenue (current day plus preceding 6 days).
3. The day-over-day growth percentage of the moving average.

- **Model Solution:**
```sql
WITH DailyAgg AS (
    SELECT 
        transaction_date,
        SUM(amount) AS daily_rev
    FROM daily_transactions
    GROUP BY transaction_date
),
MovingAverages AS (
    SELECT 
        transaction_date,
        daily_rev,
        AVG(daily_rev) OVER (
            ORDER BY transaction_date 
            ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
        ) AS trailing_7d_avg
    FROM DailyAgg
)
SELECT 
    transaction_date,
    daily_rev,
    ROUND(trailing_7d_avg, 2) AS trailing_7d_avg,
    ROUND(
        100.0 * (trailing_7d_avg - LAG(trailing_7d_avg) OVER (ORDER BY transaction_date)) 
        / NULLIF(LAG(trailing_7d_avg) OVER (ORDER BY transaction_date), 0), 
        2
    ) AS ma_growth_pct
FROM MovingAverages
ORDER BY transaction_date;
```
- **Topic Mapping:** Window Aggregations, Frame Specifications, Time-Series SQL.

---

### Problem 3.3: First-Touch vs Last-Touch Multi-Channel Attribution (8 Marks)
**Table Schema:** `touchpoints(user_id INT, touch_time TIMESTAMP, marketing_channel VARCHAR(50), converted INT, revenue DECIMAL(10,2))`  
*Context:* A user may have multiple marketing touchpoints prior to converting.  
**Task:** Write a query that reports, for converting users (`converted = 1`):
1. The `first_touch_channel` and `last_touch_channel`.
2. Total revenue attributed to each channel under First-Touch Attribution.
3. Total revenue attributed to each channel under Last-Touch Attribution.

- **Model Solution:**
```sql
WITH RankedTouches AS (
    SELECT 
        user_id,
        marketing_channel,
        revenue,
        ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY touch_time ASC) AS first_rn,
        ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY touch_time DESC) AS last_rn
    FROM touchpoints
    WHERE user_id IN (SELECT DISTINCT user_id FROM touchpoints WHERE converted = 1)
),
Attributions AS (
    SELECT 
        MAX(CASE WHEN first_rn = 1 THEN marketing_channel END) AS first_channel,
        MAX(CASE WHEN last_rn = 1 THEN marketing_channel END) AS last_channel,
        MAX(revenue) AS rev
    FROM RankedTouches
    GROUP BY user_id
)
SELECT 
    ch.channel,
    COALESCE(SUM(CASE WHEN a.first_channel = ch.channel THEN a.rev ELSE 0 END), 0) AS first_touch_revenue,
    COALESCE(SUM(CASE WHEN a.last_channel = ch.channel THEN a.rev ELSE 0 END), 0) AS last_touch_revenue
FROM (SELECT DISTINCT marketing_channel AS channel FROM touchpoints) ch
LEFT JOIN Attributions a ON ch.channel = a.first_channel OR ch.channel = a.last_channel
GROUP BY ch.channel
ORDER BY last_touch_revenue DESC;
```
- **Topic Mapping:** Attribution Modeling, Conditional Aggregation, CTEs.

---

## SECTION 4: Product Analytics & Decision Science Caselet (25 Marks)

### Case Scenario: Diagnosing Search-to-Order Conversion Drop
A quick-commerce delivery app noticed that weekly search-to-cart conversion dropped from 24% to 17% in the Bengaluru territory over the last 10 days.

#### Task 4.1: Mathematical Metric Decomposition (8 Marks)
Write out the MECE mathematical equation decomposing Search-to-Order conversion into constituent funnel ratios.

- **Model Solution:**
  $$\text{Conversion Rate} = \frac{\text{Completed Orders}}{\text{Search Sessions}}$$
  Decomposed as:
  $$\frac{\text{Search Sessions with Results}}{\text{Total Search Sessions}} \times \frac{\text{Product Click Sessions}}{\text{Search Sessions with Results}} \times \frac{\text{Cart Add Sessions}}{\text{Product Click Sessions}} \times \frac{\text{Checkout Start Sessions}}{\text{Cart Add Sessions}} \times \frac{\text{Completed Orders}}{\text{Checkout Start Sessions}}$$
  This isolates whether the leak originates from: (1) Zero-result search query rate, (2) Relevance/Click-through rate, (3) Out-of-stock cart additions, or (4) Payment gateway failures.

#### Task 4.2: Hypothesis Generation & Verification Queries (10 Marks)
State 3 mutually exclusive hypotheses for why search-to-cart dropped, and outline the specific SQL query logic to validate each.

- **Model Solution:**
  1. *Hypothesis 1 (Inventory Stockouts):* A major dark-store supply disruption caused out-of-stock rates on top-50 SKU searches.
     - *Query:* Aggregate search queries where returned item `stock_quantity = 0` grouped by dark store ID.
  2. *Hypothesis 2 (Search Algorithm Glitch):* A recent app update corrupted search spell-correction, causing high zero-result rates on typo queries.
     - *Query:* Calculate `zero_result_rate = COUNT(CASE WHEN results_count = 0 THEN 1 END) / COUNT(*)` segmented by app version (v4.1 vs v4.2).
  3. *Hypothesis 3 (Delivery SLA Banner Friction):* Rain in Bengaluru triggered rain-fee banners (₹40 surcharge + 45-min delivery estimate) on the search results screen.
     - *Query:* Compare conversion on search sessions where `delivery_fee > 0` vs `delivery_fee = 0`.

#### Task 4.3: Strategic Decision & Tradeoff (7 Marks)
Data confirms that zero-result searches spiked by 300% on the new app release v4.2 due to an unhandled exception in the semantic search API. However, v4.2 also includes a new high-margin sponsored ads feature generating ₹20 Lakhs daily. How do you advise the Chief Product Officer?

- **Model Solution:**
  1. *Quantify Net Revenue Impact:*
     - A 7% conversion drop across 500,000 daily searches $= 35,000\text{ lost orders daily}$.
     - At ₹350 AOV and 15% contribution margin, lost daily profit $= 35,000 \times ₹350 \times 0.15 = \mathbf{₹18.375\text{ Lakhs daily}}$ in core operational profit.
     - More critically, customer churn accelerates when searches fail.
  2. *Recommendation:* Do NOT revert the entire app if possible. Immediately deploy a server-side feature flag falling back to the legacy v4.1 keyword search engine while keeping the sponsored ad carousel live. If decoupled rollback is not possible, rollback immediately: the ₹18.4L daily margin loss exceeds the sponsored ad gain when factoring in customer lifetime value erosion.
- **Topic Mapping:** Funnel Analytics, Root-Cause Analysis, Product Decision Science.

---

## 📊 Comprehensive Objective Scoring Rubric

| Total Score | Placement Readiness Evaluation | Recommended Next Step |
| :---: | :--- | :--- |
| **$\ge 85$ Marks** | **Tier 1 Placement Offer Ready** (Top-tier Analytics, FinTech & Decision Science firms) | Proceed to rapid formula revision and timed whiteboard mock interviews. |
| **70 – 84 Marks** | **Strong Foundation with Minor Polish Needed** | Review missed proofs in Section 1 or refine SQL execution speed in Section 3. |
| **$< 70$ Marks** | **Foundational Gaps Identified** | Restudy [03_domain-knowledge.md](03_domain-knowledge.md) and execute [laboratories/](../laboratories/). |
