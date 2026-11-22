# 03. Analytics & Decision Science: Core Statistical, Experimentation & ML Foundations

> **Focus:** Theoretical rigor, mathematical formulations, causal inference, predictive modeling, and unit economics.
> **Target Roles:** Decision Scientist, Quantitative Analyst, Product Data Scientist, Growth Analytics Consultant.
> **Standard References:** Blitzstein & Hwang [SRC-001], Wasserman [SRC-002], Kohavi et al. [SRC-007], James et al. (ISLP) [SRC-004].

---

## 1. Mathematical Statistics & Probability Foundations

### 1.1 Probability Axioms & Conditional Reasoning
- **Kolmogorov Axioms:**
  1. $P(E) \ge 0$ for any event $E$.
  2. $P(\Omega) = 1$ where $\Omega$ is the sample space.
  3. For mutually exclusive events $E_1, E_2, \dots$, $P(\bigcup_{i=1}^\infty E_i) = \sum_{i=1}^\infty P(E_i)$.
- **Bayes' Theorem & Total Probability:**
  $$P(A|B) = \frac{P(B|A) P(A)}{P(B)} = \frac{P(B|A) P(A)}{\sum_{i} P(B|A_i) P(A_i)}$$
- **Law of Total Expectation & Total Variance:**
  $$E[X] = E[E[X|Y]]$$
  $$Var(X) = E[Var(X|Y)] + Var(E[X|Y])$$
  *Interpretation:* Total variance decomposes into unexplained within-group variance (expected conditional variance) and explained between-group variance (variance of conditional expectations).

### 1.2 Essential Distributions in Decision Science
| Distribution | Support | PDF / PMF | Mean | Variance | Practical Analytics Application |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Bernoulli($p$)** | $k \in \{0, 1\}$ | $p^k (1-p)^{1-k}$ | $p$ | $p(1-p)$ | Click-through, conversion, binary churn |
| **Binomial($n, p$)** | $k \in \{0, 1, \dots, n\}$ | $\binom{n}{k} p^k (1-p)^{n-k}$ | $np$ | $np(1-p)$ | Conversions in an A/B test bucket of size $n$ |
| **Poisson($\lambda$)** | $k \in \{0, 1, 2, \dots\}$ | $\frac{\lambda^k e^{-\lambda}}{k!}$ | $\lambda$ | $\lambda$ | Support tickets/hour, server error counts |
| **Normal($\mu, \sigma^2$)** | $x \in \mathbb{R}$ | $\frac{1}{\sigma \sqrt{2\pi}} e^{-\frac{(x-\mu)^2}{2\sigma^2}}$ | $\mu$ | $\sigma^2$ | CLT asymptotics, revenue per user across large cohorts |
| **Lognormal($\mu, \sigma$)** | $x > 0$ | $\frac{1}{x\sigma\sqrt{2\pi}} e^{-\frac{(\ln x - \mu)^2}{2\sigma^2}}$ | $e^{\mu + \sigma^2/2}$ | $(e^{\sigma^2} - 1)e^{2\mu + \sigma^2}$ | Order value, user dwell time, claim amounts |
| **Exponential($\lambda$)** | $x \ge 0$ | $\lambda e^{-\lambda x}$ | $1/\lambda$ | $1/\lambda^2$ | Time until next customer purchase/visit |

---

## 2. Hypothesis Testing & Experimentation (A/B Testing)

### 2.1 Neyman-Pearson Framework & Error Topology
- **Null ($H_0$) vs Alternative ($H_1$):**
  - Type I Error ($\alpha$): Reject $H_0$ when $H_0$ is true (False Positive). Standard: $\alpha = 0.05$.
  - Type II Error ($\beta$): Fail to reject $H_0$ when $H_1$ is true (False Negative). Standard: $\beta = 0.20$.
  - Statistical Power ($1 - \beta$): Probability of detecting a true effect of size $\delta$. Standard: $80\%$.

### 2.2 Sample Size & Minimum Detectable Effect (MDE) Derivation
For comparing two independent means with equal sample size $n$ and known variance $\sigma^2$:
$$n = \frac{2 (Z_{1 - \alpha/2} + Z_{1 - \beta})^2 \sigma^2}{\delta^2}$$
For a standard two-tailed test with $\alpha = 0.05$ ($Z_{0.975} \approx 1.96$) and power $80\%$ ($Z_{0.80} \approx 0.84$):
$$n \approx \frac{16 \sigma^2}{\delta^2}$$
For proportion metrics (Conversion Rate $p$), where $\sigma^2 \approx p(1-p)$:
$$n \approx \frac{16 \cdot p(1-p)}{\delta^2}$$

### 2.3 Variance Reduction: CUPED (Controlled-experiment Using Pre-Experiment Data)
- **Problem:** User-level variance dilutes signal and requires large sample sizes.
- **Formulation:** Let $Y$ be the experiment outcome metric and $X$ be the pre-experiment baseline metric for the same user.
  $$\tilde{Y}_i = Y_i - \theta (X_i - E[X])$$
  The optimal $\theta$ that minimizes $Var(\tilde{Y})$ is:
  $$\theta^* = \frac{Cov(Y, X)}{Var(X)}$$
  The reduced variance is:
  $$Var(\tilde{Y}) = Var(Y) (1 - \rho_{XY}^2)$$
  *Impact:* If pre- and post-experiment metric correlation $\rho = 0.7$, variance is reduced by $1 - 0.7^2 = 51\%$, cutting required sample size by half!

### 2.4 Experimentation Pitfalls
1. **Peeking Problem & Alpha Spending:** Checking p-values continuously inflates Type I error from $5\%$ to over $20-30\%$. Solution: Fixed-horizon tests or sequential testing (mSPRT).
2. **Sample Ratio Mismatch (SRM):** If traffic split differs significantly from intended ratio (e.g., 50:50 expected vs 50.8:49.2 observed with $N=100,000$), run a Chi-Square Goodness-of-Fit test ($p < 0.001$). Indicates systemic selection bias (e.g., redirect latency drop-off).
3. **Multiple Testing Correction:**
   - Bonferroni: $\alpha_{adj} = \alpha / m$ (controls FWER, highly conservative).
   - Benjamini-Hochberg (FDR): Rank $p$-values $p_{(1)} \le \dots \le p_{(m)}$; find largest $k$ such that $p_{(k)} \le \frac{k}{m} Q$.

---

## 3. Causal Inference Beyond Randomized Trials

When pure A/B testing is infeasible (e.g., national pricing change, state-wide rollout), apply quasi-experimental methods:

### 3.1 Difference-in-Differences (DiD)
- **Model:**
  $$Y_{it} = \beta_0 + \beta_1 \cdot Treatment_i + \beta_2 \cdot Post_t + \delta_{DiD} (Treatment_i \times Post_t) + \varepsilon_{it}$$
- **Identification Assumption:** **Parallel Trends Assumption** — in the absence of treatment, the average change in the outcome would have been identical across treatment and control groups.
- **Verification:** Plot pre-treatment periods across both groups to confirm parallel trajectory.

### 3.2 Propensity Score Matching (PSM)
- Match treated units with control units having identical probability of receiving treatment: $e(X) = P(T=1|X)$.
- Balances high-dimensional confounders without assuming linear functional forms.

---

## 4. Machine Learning & Predictive Modeling Diagnostics

### 4.1 Loss Functions & Optimization
- **Binary Cross-Entropy (Log-Loss):**
  $$\mathcal{L}(y, \hat{p}) = - \frac{1}{N} \sum_{i=1}^N \left[ y_i \ln \hat{p}_i + (1 - y_i) \ln (1 - \hat{p}_i) \right]$$
- **Regularization Geometry:**
  - Ridge ($L_2$): Adds $\lambda \sum w_j^2$ (shrinks weights proportionally, retains all features).
  - Lasso ($L_1$): Adds $\lambda \sum |w_j|$ (sets coefficients exactly to zero, performs feature selection).

### 4.2 Class Imbalance & Evaluation Geometry
Under extreme class imbalance (e.g., $1\%$ failure rate in bridge infrastructure or fraud):
- **ROC-AUC Fallacy:** ROC curves plot True Positive Rate ($Recall$) vs False Positive Rate ($\frac{FP}{TN + FP}$). When $TN$ is massive, $FPR$ stays minuscule despite many false positives, artificially inflating ROC-AUC to $>0.95$.
- **PR-AUC (Precision-Recall AUC):** Evaluates Precision ($\frac{TP}{TP + FP}$) vs Recall ($\frac{TP}{TP + FN}$). Because $TN$ is completely excluded, PR-AUC penalizes false alarms heavily.

### 4.3 Model Calibration & Interpretability (SHAP)
- **Calibration:** A model is well-calibrated if among instances predicted with probability $p$, exactly $p$ proportion belong to the positive class. Evaluated using Reliability Diagrams and Brier Score:
  $$BS = \frac{1}{N} \sum_{i=1}^N (\hat{p}_i - y_i)^2$$
- **SHAP (SHapley Additive exPlanations):** Rooted in cooperative game theory:
  $$\phi_i = \sum_{S \subseteq F \setminus \{i\}} \frac{|S|!(|F| - |S| - 1)!}{|F|!} \left[ f(S \cup \{i\}) - f(S) \right]$$
  Provides local feature attribution guarantees: Efficiency, Symmetry, Dummy player, and Additivity.

---

## 5. Decision Science & Business Unit Economics

### 5.1 Core Commercial Equations
- **Customer Lifetime Value (LTV):**
  $$LTV = \frac{\text{Average Margin per User per Period}}{\text{Churn Rate per Period}}$$
  With discount rate $r$: $LTV = \sum_{t=1}^\infty \frac{m \cdot (1 - c)^t}{(1 + r)^t} = \frac{m (1-c)}{r + c}$.
- **Customer Acquisition Cost (CAC) Payback:**
  $$\text{CAC Payback Period (Months)} = \frac{\text{Blended CAC}}{\text{Monthly Gross Profit Margin per User}}$$
- **Rule of Thumb:** Healthy venture/business economics require $LTV / CAC \ge 3.0$ and CAC Payback $\le 12$ months.
