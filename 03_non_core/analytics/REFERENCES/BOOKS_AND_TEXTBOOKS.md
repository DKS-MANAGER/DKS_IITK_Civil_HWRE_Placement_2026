# Master Bibliography: Books & Textbooks for Analytics Placement

> **Citation Standard:** Verified editions, core chapters, key concepts, and topic mapping.

---

## 1. Statistics & Probability

### [SRC-001] Blitzstein, J. K., & Hwang, J. (2019). *Introduction to Probability* (2nd ed.). Chapman and Hall/CRC.
- **Access:** Freely available online at [probabilitybook.net](https://probabilitybook.net/).
- **Core Chapters:**
  - Chapter 1: Why Probability? (Sample spaces, conditioning, Bayes\' rule)
  - Chapter 3: Random Variables and their Distributions (PMF, CDF, Expectation)
  - Chapter 4: Expectation and Variance (Linearity of expectation, indicator variables)
  - Chapter 7: Joint Distributions (Covariance, correlation, conditional expectation)
  - Chapter 8: Transformations (Change of variables)
  - Chapter 10: Inequalities and Limit Theorems (Markov, Chebyshev, Law of Large Numbers, Central Limit Theorem)
- **Concepts to Master:** Linearity of expectation under dependence; Law of Total Variance $(Var(X) = E[Var(X|Y)] + Var(E[X|Y])$); Central Limit Theorem convergence.
- **Repository Mapping:** analytics/03_domain-knowledge.md, analytics/06_question-bank.md, analytics/09_rapid-revision.md.

### [SRC-002] Wasserman, L. (2004). *All of Statistics: A Concise Course in Statistical Inference*. Springer.
- **Access:** Standard university textbook / SpringerLink.
- **Core Chapters:**
  - Chapter 6: Models, Statistical Inference and Learning
  - Chapter 7: Estimating the CDF and Statistical Functionals (Plug-in principle, bootstrap)
  - Chapter 9: Maximum Likelihood Estimation (Score function, Fisher information, Wald test)
  - Chapter 10: Hypothesis Testing and p-values (Neyman-Pearson lemma, Likelihood ratio test)
  - Chapter 13: Linear and Logistic Regression
- **Concepts to Master:** Bias-variance tradeoff in parameter estimation; asymptotic normality of MLE; Type I/II errors and statistical power.
- **Repository Mapping:** analytics/03_domain-knowledge.md, analytics/04_tools-and-technical-stack.md.

### [SRC-003] Casella, G., & Berger, R. L. (2002). *Statistical Inference* (2nd ed.). Duxbury.
- **Core Chapters:** Chapters 5 (Properties of a Random Sample), 7 (Point Estimation), 8 (Hypothesis Testing).
- **Repository Mapping:** analytics/03_domain-knowledge.md.

---

## 2. Machine Learning & Statistical Learning

### [SRC-004] James, G., Witten, D., Hastie, T., Tibshirani, R., & Taylor, J. (2023). *An Introduction to Statistical Learning with Applications in Python (ISLP)*. Springer.
- **Access:** Freely available online at [statlearning.com](https://www.statlearning.com/).
- **Core Chapters:**
  - Chapter 2: Statistical Learning (Supervised vs unsupervised, bias-variance)
  - Chapter 3: Linear Regression (Hypothesis tests, multicollinearity, VIF)
  - Chapter 4: Classification (Logistic regression, LDA, QDA, evaluation metrics)
  - Chapter 5: Resampling Methods (K-fold cross-validation, Bootstrap)
  - Chapter 6: Linear Model Selection and Regularization (Ridge, Lasso, ElasticNet)
  - Chapter 8: Tree-Based Methods (Decision trees, Bagging, Random Forests, Boosting)
  - Chapter 9: Support Vector Machines
  - Chapter 10: Deep Learning & Unsupervised Learning (PCA, K-means, Hierarchical)
- **Concepts to Master:** Bias-variance decomposition; L1 vs L2 regularization shrinkage geometry; ROC-AUC vs PR-AUC under severe class imbalance; Tree splitting criteria (Gini impurity vs Information Gain).
- **Repository Mapping:** analytics/03_domain-knowledge.md, analytics/04_tools-and-technical-stack.md, analytics/11_projects.md.

### [SRC-005] Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The Elements of Statistical Learning: Data Mining, Inference, and Prediction* (2nd ed.). Springer.
- **Access:** Freely available online at [hastie.su.domains/ElemStatLearn](https://hastie.su.domains/ElemStatLearn/).
- **Core Chapters:** Chapter 10 (Boosting and Additive Trees), Chapter 7 (Model Assessment and Selection).
- **Repository Mapping:** analytics/03_domain-knowledge.md, analytics/11_projects.md.

### [SRC-006] Géron, A. (2022). *Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow* (3rd ed.). O\'Reilly Media.
- **Core Chapters:** Chapters 2 (End-to-End Machine Learning Project), 3 (Classification), 4 (Training Models), 7 (Ensemble Learning and Random Forests).
- **Repository Mapping:** analytics/04_tools-and-technical-stack.md, data-analyst/04_tools-and-technical-stack.md.

---

## 3. Business Analytics, Experimentation & Causal Inference

### [SRC-007] Kohavi, R., Tang, D., & Xu, Y. (2020). *Trustworthy Online Controlled Experiments: A Practical Guide to A/B Testing*. Cambridge University Press.
- **Access:** [experimentguide.com](https://experimentguide.com/).
- **Core Chapters:**
  - Chapter 2: Running and Analyzing Experiments (End-to-end overview)
  - Chapter 3: Twyman\'s Law and Experimentation Trustworthiness
  - Chapter 17: Variance Reduction (CUPED - Controlled-experiment Using Pre-Experiment Data)
  - Chapter 18: Sample Ratio Mismatch (SRM) detection via Chi-square goodness-of-fit
  - Chapter 19: Peeking, Multiple Testing, and False Positive Rate inflation
- **Concepts to Master:** Minimum Detectable Effect (MDE); Sample size derivation formula:  = \frac{2(Z_{\alpha/2} + Z_{\beta})^2 \sigma^2}{\delta^2}$; CUPED variance reduction formula: $\tilde{Y} = Y - \theta (X - E[X])$ where $\theta = \frac{Cov(Y, X)}{Var(X)}$; SRM root causes (redirect bots, cache invalidation, latency discrepancies).
- **Repository Mapping:** analytics/03_domain-knowledge.md, analytics/06_question-bank.md, business-analyst/04_data-and-analytics/statistics.md.

### [SRC-008] Provost, F., & Fawcett, T. (2013). *Data Science for Business: What You Need to Know about Data Mining and Data-Analytic Thinking*. O\'Reilly Media.
- **Core Chapters:** Chapters 7 (Decision Analytic Thinking: What is a Good Model?), 9 (Evidence and Probabilities), 11 (Solving Business Problems with Data).
- **Repository Mapping:** analytics/01_role-overview.md, business-analyst/03_business-knowledge.md.

---

## 4. SQL, Relational Architecture & Dimensional Modeling

### [SRC-009] Silberschatz, A., Korth, H. F., & Sudarshan, S. (2020). *Database System Concepts* (7th ed.). McGraw-Hill.
- **Core Chapters:** Chapters 3-4 (SQL Queries and Intermediate SQL), 6-7 (Database Design and Normalization: 1NF, 2NF, 3NF, BCNF), 14 (Transactions and ACID properties).
- **Repository Mapping:** data-analyst/03_domain-knowledge.md, data-analyst/06_question-bank.md.

### [SRC-010] Kimball, R., & Ross, M. (2013). *The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling* (3rd ed.). Wiley.
- **Core Chapters:** Chapters 1-2 (Dimensional Modeling Primer: Fact vs Dimension Tables, Star vs Snowflake schemas, Grain definition), Chapter 5 (Slowly Changing Dimensions: SCD Type 1, Type 2, Type 3).
- **Repository Mapping:** data-analyst/03_domain-knowledge.md, data-analyst/11_projects.md.

---

## 5. Business Analysis & Problem Solving Frameworks

### [SRC-011] International Institute of Business Analysis. (2015). *A Guide to the Business Analysis Body of Knowledge (BABOK Guide)* (v3). IIBA.
- **Core Knowledge Areas:** Business Analysis Planning and Monitoring; Elicitation and Collaboration; Requirements Life Cycle Management; Strategy Analysis; Requirements Analysis and Design Definition (RADD).
- **Repository Mapping:** business-analyst/02_skills-and-competencies.md, business-analyst/06_question-bank.md.

### [SRC-012] Minto, B. (2009). *The Pyramid Principle: Logic in Writing and Thinking* (3rd ed.). Financial Times / Prentice Hall.
- **Core Frameworks:** SCQA (Situation, Complication, Question, Answer); Inductive vs Deductive reasoning structures; Top-down executive communication.
- **Repository Mapping:** business-analyst/05_interview-preparation.md, analytics/05_interview-preparation.md.

### [SRC-013] Cheng, V. (2012). *Case Interview Secrets*. Look Over My Shoulder.
- **Core Frameworks:** Hypothesis-driven problem solving; Issue trees; Profitability framework ( = (Price - Variable Cost) \times Volume - Fixed Cost$); Market entry and capacity expansion frameworks.
- **Repository Mapping:** business-analyst/05_interview-preparation.md, business-analyst/07_case-practice.md.

---

## 6. Visualization & Executive Reporting

### [SRC-014] Knaflic, C. N. (2015). *Storytelling with Data: A Data Visualization Guide for Business Professionals*. Wiley.
- **Core Principles:** Reducing cognitive load and chart clutter; Preattentive visual attributes (color, size, position); Choosing the right visual (never use pie charts for >3 categories, avoid 3D charts).
- **Repository Mapping:** data-analyst/02_skills-and-competencies.md, business-analyst/04_data-and-analytics/data-interpretation.md.

### [SRC-015] Tufte, E. R. (2001). *The Visual Display of Quantitative Information* (2nd ed.). Graphics Press.
- **Core Principles:** Data-to-ink ratio maximization; Eliminating \'chartjunk\'; Graphical integrity and the Lie Factor.
- **Repository Mapping:** data-analyst/02_skills-and-competencies.md.
