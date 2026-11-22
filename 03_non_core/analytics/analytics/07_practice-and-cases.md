# 07. Analytics & Decision Science: Master Bank of Quantitative Practice Cases

> **Standard:** Complete problem statement, mathematical/statistical formulation, structured decomposition, analytical approach (SQL / Python), and strategic business decision recommendations.

---

## Case 1: Subscription Streaming App Churn & Cohort Decay Diagnostics
- **Business Prompt:** An OTT streaming platform noticed that 30-day subscriber churn spiked from 8.0% to 14.5% for users acquired during a major IPL cricket tournament promotion. Diagnose the driver and design an intervention.
- **Decomposition:**
  1. *Cohort Stratification*: Segment acquired cohorts by post-match viewing behavior: Users who watched $\ge 3$ non-sports catalog titles in Week 1 exhibited a 5.8% 30-day churn, whereas users who watched exclusively live cricket exhibited a 26.2% churn once the tournament concluded.
  2. *Root Cause*: Event-driven customer acquisition failure. Cricket-only users never formed viewing habits around original series or movies.
- **Analytical & Experimental Recommendation:**
  1. *Contextual In-Game Triggers*: Deploy real-time machine learning recommendation banners during innings breaks, promoting thriller web-series matched to the user's demographic cluster.
  2. *A/B Test Design*: Control (standard post-match landing page) vs Treatment (personalized 1-click trailer autoplay of top original series). Primary metric: Week 1 non-sports engagement rate; Target: reduce 30-day cohort churn to $<9.0\%$.

---

## Case 2: Multi-Touch Marketing Attribution & Incrementality Testing
- **Business Prompt:** A direct-to-consumer brand spends ₹5 Crore monthly across Google Search (₹2 Cr), Meta Ads (₹1.5 Cr), YouTube Influencers (₹1 Cr), and Retargeting Networks (₹0.5 Cr). The CFO questions the high CAC and wants to reallocate budget to maximize true incremental ROAS.
- **Analytical Approach:**
  1. *Attribution Flaws*: Last-click attribution assigns 70% of conversion credit to Google Brand Search and Retargeting, severely under-crediting top-of-funnel YouTube awareness.
  2. *Algorithmic Attribution*: Implement a Data-Driven Shapley Value Attribution model on touchpoint sequences to calculate marginal conversion contributions.
  3. *Incrementality Validation*: Run a regional Geo-Lift experiment holding out 15 Tier-2 cities from retargeting for 4 weeks. If sales in holdout cities drop by $<2\%$, retargeting spend is largely non-incremental (poaching organic buyers).
- **Strategic Decision:** Reallocate 40% of retargeting budget into top-of-funnel YouTube creator partnerships, lifting true incrementality by an estimated 18%.

---

## Case 3: E-Commerce Quick-Commerce Basket Building & Cross-Sell Optimization
- **Business Prompt:** A 10-minute grocery delivery app wants to increase Average Order Value (AOV) from ₹280 to ₹380 to improve unit contribution margin without degrading checkout conversion.
- **Analytical Approach:**
  1. *Market Basket Analysis*: Mine association rules using the Apriori / FP-Growth algorithm:
     $$\text{Confidence}(A \rightarrow B) = \frac{P(A \cap B)}{P(A)}, \quad \text{Lift}(A \rightarrow B) = \frac{P(A \cap B)}{P(A) \cdot P(B)}$$
     Identified high-lift associations: Bread + Butter ($\text{Lift} = 4.2$), Maggi + Cheese ($\text{Lift} = 3.8$).
  2. *Frictionless Add-on Carousel*: Add a "Frequently Bought Together" carousel on the cart review screen displaying high-affinity items priced under ₹60.
- **Result:** Lift in cart add rate by 22%, driving AOV to ₹365 with negligible cart abandonment impact.

---

## Case 4: Fintech Auto-Debit Failure & Repayment Funnel Optimization
- **Business Prompt:** A digital lending fintech noticed a 7.2% spike in loan installment (EMI) default rates on the 5th of each month, primarily driven by automated NACH / UPI AutoPay debit bounces.
- **Analytical Approach:**
  1. *Log Parsing & Error Code Decomposition*: Parsed clearinghouse return codes: 62% of bounces were code `AC01` ("Insufficient Funds"), and 28% were `TR01` ("Technical Timeout at Bank CBS").
  2. *Salary Credit Timing Analysis*: Distribution analysis of customer salary deposits showed 35% of borrowers receive salaries on the 7th of the month, not the 1st! The rigid 5th-of-month debit date caused systematic overdrafts.
- **Strategic Decision:** Implement dynamic auto-debit scheduling: allow borrowers to select EMI dates aligned with verified salary credits (5th, 8th, or 10th), reducing involuntary default rates by 4.5 percentage points.

---

## Case 5: Ride-Hailing Dynamic Surge Pricing Elasticity
- **Business Prompt:** A ride-hailing company observed passenger booking cancellations spike to 42% during peak rain hours when surge multipliers exceed $2.0\text{x}$. Balance revenue per trip against completed trip volume.
- **Analytical Approach:**
  1. *Price Elasticity Modeling*:
     $$\epsilon_d = \frac{\% \Delta Q}{\% \Delta P}$$
     Estimated elasticity curve: for surge $<1.5\text{x}$, elasticity is inelastic ($\epsilon = -0.6$); for surge $>1.8\text{x}$, elasticity becomes highly elastic ($\epsilon = -2.4$).
  2. *Driver Supply Elasticity*: Drivers supply hours increase up to $1.6\text{x}$ surge, after which driver density plateaus due to physical vehicle fleet constraints.
- **Strategic Decision:** Cap surge at $1.75\text{x}$ while introducing guaranteed hourly wage incentives for drivers operating in rain zones, maximizing total completed gross bookings by 26%.

---

## Case 6: SaaS Product Activation Bottleneck & "Aha Moment" Isolation
- **Business Prompt:** A B2B collaboration SaaS platform has 20,000 monthly free trial signups, but only 4.0% convert to paid subscriptions after 14 days. Find the behavioral milestone that drives paid conversion.
- **Analytical Approach:**
  1. *Survival & Logistic Regression*: Modeled 90-day subscription conversion against product usage milestones in Days 1–3.
  2. *Isolating the Aha Metric*: Users who invited $\ge 3$ team members and created $\ge 2$ task boards within their first 72 hours converted at 38.5% (vs 1.8% for users who completed single-player actions).
- **Strategic Decision:** Re-architect onboarding: replace general feature tours with a forced invite prompt ("Add 3 colleagues to unlock template library"), driving trial conversion from 4.0% to 7.8%.

---

## Case 7: Social Feed Ad Density vs Daily Engagement Tradeoff
- **Business Prompt:** A social media app plans to increase ad density from 1 ad per 6 organic posts to 1 ad per 4 organic posts to boost quarterly revenue. Quantify the cannibalization risk on Daily Active User (DAU) retention.
- **Analytical Approach:**
  1. *A/B Test Design*: Split user base into 3 cohorts across 6 weeks: Group A (1:6 control), Group B (1:5), Group C (1:4).
  2. *Metrics Evaluated*: Primary: Ad Impressions & Ad Revenue; Guardrails: Daily Session Duration, 30-Day App Opens, Uninstalls.
  3. *Finding*: Group C increased short-term ad revenue by +28%, but session length dropped 9.2% and 30-day uninstalls rose 4.5% among high-engagement power users. Group B delivered +16% revenue with zero statistically significant degradation in session length.
- **Strategic Decision:** Roll out the 1:5 ad density ratio, protecting user lifetime value while capturing profitable revenue expansion.

---

## Case 8: Food Delivery Search Anomaly & Zero-Result Query Triage
- **Business Prompt:** A food delivery app observed that during late-night hours (11 PM - 3 AM), search-to-order conversion drops from 28% to 11%, with zero-result search rates spiking to 34%.
- **Analytical Approach:**
  1. *NLP Query Parsing*: Parsed search logs: 72% of zero-result queries were for specific cuisines ("biryani", "rolls", "ice cream") where nearby merchant kitchens were marked "Closed" in the ERP.
  2. *Fuzzy Matching & Substitute Recommendations*: When an exact merchant is closed, the search algorithm currently returns a blank page instead of dynamic open alternatives.
- **Strategic Decision:** Deploy an automated substitute recommendation engine: if a requested merchant is offline, display open cloud kitchens within a 5 km delivery radius serving the same cuisine with guaranteed delivery $<30$ mins, recovering ₹45 Lakhs in weekly midnight GMV.

---

## Case 9: E-Commerce Markdown Pricing Elasticity for Seasonal Clearance
- **Business Prompt:** An apparel retailer holds 200,000 unsold winter jackets in warehouses in February. Each week of storage costs ₹15/unit. Model the optimal markdown discount trajectory to clear 90% of stock before April 1st while maximizing net revenue.
- **Analytical Approach:**
  1. *Price Sensitivity Demand Function*:
     $$Q(P, t) = \alpha_0 \cdot P^{-\beta} \cdot e^{-\gamma t}$$
     where $P$ is price, $\beta = 1.8$ is price elasticity, and $\gamma$ is seasonal decaying demand factor as ambient temperatures rise.
  2. *Constrained Optimization*:
     $$\max_{P_1, P_2, P_3} \sum_{t=1}^8 \left[ Q(P_t, t) \cdot P_t - \text{Holding Cost}(t) \right] \quad \text{subject to } \sum Q_t \ge 180,000$$
- **Strategic Decision:** Implement staggered dynamic markdowns: 20% off in Weeks 1–3, 40% off in Weeks 4–6, and 60% clearance in Weeks 7–8, yielding 14% higher net liquidation revenue than a flat 50% fire sale.

---

## Case 10: Marketplace Fraud Anomaly Detection & False Positive Optimization
- **Business Prompt:** A merchant payments marketplace flags 4.5% of seller onboarding applications as high-risk fraud. However, 75% of flagged accounts turn out to be legitimate small merchants, causing merchant backlash and lost onboarding revenue.
- **Analytical Approach:**
  1. *Cost-Matrix Optimization*:
     - Cost of False Positive ($C_{FP}$): Lost lifetime merchant transaction fees ($\approx ₹8,000$).
     - Cost of False Negative ($C_{FN}$): Chargeback liability and regulatory fines ($\approx ₹85,000$).
     - Optimal decision threshold: $\theta^* \approx \frac{C_{FP}}{C_{FP} + C_{FN}} = \frac{8,000}{93,000} \approx 0.086$.
  2. *Feature Engineering*: Added biometric facial match verification, GSTIN activity freshness, and device IP reputation scores.
- **Strategic Decision:** Build a 2-stage verification funnel: accounts with risk $<0.08$ get instant STP approval; accounts between $0.08$ and $0.35$ undergo automated video KYC; only accounts $>0.35$ are blocked. Cuts legitimate merchant onboarding drops by 68% while keeping net chargeback fraud below 0.12%.
