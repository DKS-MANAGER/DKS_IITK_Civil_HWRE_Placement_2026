# Official Documentation & Technical API Standards

> **Standard:** Definitive source of truth for version-specific syntax, parameters, and computational behavior.

---

## 1. Programming & Computational Libraries

### [DOC-001] Python 3 Official Documentation
- **URL:** [docs.python.org/3](https://docs.python.org/3/)
- **Core References:** Standard library (collections, itertools, datetime, math, 
e).
- **Target Standard:** Python 3.10+ syntax and type hinting.

### [DOC-002] NumPy Reference
- **URL:** [numpy.org/doc/stable](https://numpy.org/doc/stable/)
- **Core APIs:** 
darray broadcasting rules, vectorized indexing, linear algebra (
p.linalg), random sampling (
p.random.default_rng).

### [DOC-003] Pandas User Guide & API Reference
- **URL:** [pandas.pydata.org/docs](https://pandas.pydata.org/docs/)
- **Core APIs:** DataFrame indexing (.loc, .iloc), GroupBy aggregations (.agg, .transform, .apply), Reshaping (.pivot_table, .melt), Window operations (.rolling, .expanding), Missing data (.isna, .fillna, .interpolate).

### [DOC-004] SciPy Documentation
- **URL:** [docs.scipy.org/doc/scipy](https://docs.scipy.org/doc/scipy/)
- **Core APIs:** scipy.stats (probability distributions, hypothesis tests: 	test_ind, mannwhitneyu, chisquare, ks_2samp), scipy.optimize (minimization, linear programming).

### [DOC-005] Statsmodels Documentation
- **URL:** [statsmodels.org/stable](https://www.statsmodels.org/stable/)
- **Core APIs:** statsmodels.api.OLS (regression diagnostics, Breusch-Pagan, condition number, VIF), statsmodels.tsa.stattools (dfuller, kpss, cf, pacf), statsmodels.tsa.arima.model.ARIMA.

### [DOC-006] Scikit-Learn User Guide
- **URL:** [scikit-learn.org/stable](https://scikit-learn.org/stable/)
- **Core APIs:** Pipeline, ColumnTransformer, StandardScaler, OneHotEncoder, CrossValidation (StratifiedKFold, TimeSeriesSplit), Model evaluation (
oc_auc_score, precision_recall_curve, classification_report, rier_score_loss).

---

## 2. Databases & Query Dialects

### [DOC-007] PostgreSQL 15/16 Official Documentation
- **URL:** [postgresql.org/docs/current](https://www.postgresql.org/docs/current/)
- **Core Chapters:**
  - Chapter 7: Queries (Table Expressions, Window Functions, WITH Queries/CTEs)
  - Chapter 9: Functions and Operators (String, Date/Time, Aggregate, Window)
  - Chapter 11: Indexes (B-tree, Hash, GiST, GIN, Partial Indexes, EXPLAIN ANALYZE)

---

## 3. Business Intelligence & Spreadsheets

### [DOC-008] Microsoft Power BI & DAX Documentation
- **URL:** [learn.microsoft.com/en-us/dax](https://learn.microsoft.com/en-us/dax/)
- **Core Concepts:** Evaluation Context (Row context vs Filter context), CALCULATE(), FILTER(), ALL(), ALLEXCEPT(), Time intelligence (DATEADD, SAMEPERIODLASTYEAR, DATESYTD).

### [DOC-009] Microsoft Excel Functions Reference
- **URL:** [support.microsoft.com/en-us/excel](https://support.microsoft.com/en-us/excel)
- **Core Functions:** XLOOKUP, INDEX, MATCH, FILTER, UNIQUE, LET, LAMBDA, SUMIFS, COUNTIFS.
