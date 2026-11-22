# Verified Public Datasets & Case Study Sources

> **Citation Standard:** `[DATA-001]` Publisher, Dataset Name, Version/Date, URL, License, Use in Placement Preparation, Target Leakage & Limitations.

---

## 1. Infrastructure Risk & Predictive Maintenance

### [DATA-001] Federal Highway Administration (FHWA) — National Bridge Inventory (NBI)
- **Publisher:** U.S. Department of Transportation / FHWA
- **URL:** [fhwa.dot.gov/bridge/nbi.cfm](https://www.fhwa.dot.gov/bridge/nbi.cfm)
- **License:** US Public Domain (Open Data)
- **Format:** Pipe-delimited ASCII / CSV annual flat files (over 130 discrete attributes per bridge).
- **Key Fields:** Structure Number, Year Built, Average Daily Traffic (ADT), Percent Trucks, Deck Condition, Superstructure Condition, Substructure Condition, Scour Critical Rating (Item 113), Material Design Code, Latitude/Longitude.
- **Use in Placement Preparation:** Direct empirical foundation for the Bridge Deterioration Predictive Modeling project (BridgeRisk).
- **Target Leakage Risk:** Longitudinal inspection records contain future structural ratings. In historical predictive modeling, ratings from timestamps $t > T_0$ must never leak into training matrices for interval $(T_0, T_0 + \Delta t]$.
- **Limitations:** Qualitative integer rating scale (0–9 discrete buckets); inter-inspector subjectivity across different state DOT rating teams.

---

## 2. Climate, Hydrology & Time-Series Data

### [DATA-002] ECMWF ERA5 Climate Reanalysis
- **Publisher:** European Centre for Medium-Range Weather Forecasts (ECMWF) / Copernicus Climate Change Service
- **URL:** [cds.climate.copernicus.eu](https://cds.climate.copernicus.eu/)
- **License:** Open Access (Copernicus License)
- **Format:** NetCDF / GRIB2 multi-dimensional spatio-temporal grids (hourly, 0.25° horizontal resolution).
- **Key Parameters:** 2-meter air temperature, 2-meter dewpoint, surface net solar radiation, 10-meter wind speed, surface pressure, total precipitation.
- **Use in Placement Preparation:** Empirical input for FAO-56 Penman-Monteith potential evapotranspiration ($ET_0$) and Extreme Value Gumbel Intensity-Duration-Frequency (IDF) derivation.
- **Target Leakage Risk:** Spatial grid interpolations must strictly precede temporal train/test partitioning.
- **Limitations:** Spatial smoothing over 31 km grid cells underestimates localized micro-climate convective downpours.

### [DATA-003] USGS Water Data for the Nation
- **Publisher:** U.S. Geological Survey (USGS)
- **URL:** [waterdata.usgs.gov/nwis](https://waterdata.usgs.gov/nwis)
- **License:** US Public Domain
- **Format:** REST API / JSON / Tab-delimited time-series.
- **Key Parameters:** Mean daily discharge ($\text{ft}^3/\text{s}$ or $\text{m}^3/\text{s}$), gage height, water temperature, water quality conductivity.
- **Use in Placement Preparation:** Real-world benchmark for Box-Jenkins ARIMA/SARIMA streamflow forecasting and stationarity tests.
- **Target Leakage Risk:** Upstream reservoir discharge controls must be treated as exogenous inputs; downstream forecasts must not look ahead to future dam gate releases.
- **Limitations:** Occasional missing sensor telemetry during extreme flood gauge overtopping.

---

## 3. Macroeconomics & Open Government Portals

### [DATA-004] Federal Reserve Economic Data (FRED)
- **Publisher:** Federal Reserve Bank of St. Louis
- **URL:** [fred.stlouisfed.org](https://fred.stlouisfed.org/)
- **License:** Public Domain / Open Economic Data
- **Format:** Time-series CSV / API.
- **Key Series:** Consumer Price Index (CPI), Industrial Production Index, 10-Year Treasury Yields, Civilian Unemployment Rate, Retail Sales.
- **Use in Placement Preparation:** Macroeconomic indicator integration, econometric time-series forecasting, and structural break modeling.
- **Target Leakage Risk:** Historical data revisions (first-print vs revised GDP figures). Always use vintage / unrevised series if backtesting real-time trading/forecasting strategies.

### [DATA-005] Open Government Data (OGD) Platform India (data.gov.in)
- **Publisher:** National Informatics Centre (NIC) / Government of India
- **URL:** [data.gov.in](https://data.gov.in/)
- **License:** National Data Sharing and Accessibility Policy (NDSAP) Open Data License
- **Format:** CSV / JSON / XML APIs.
- **Key Datasets:** District-wise agricultural crop production, Indian national highway toll traffic, RBI banking payment system indicators (UPI, NEFT, RTGS volumes), weather data from India Meteorological Department (IMD).
- **Use in Placement Preparation:** Indian market context business analytics, logistics routing cases, and public infrastructure due diligence.
- **Limitations:** Irregular schema versions across ministries and periodic API rate limits.

### [DATA-006] World Bank Open Data
- **Publisher:** The World Bank Group
- **URL:** [data.worldbank.org](https://data.worldbank.org/)
- **License:** Creative Commons Attribution 4.0 (CC-BY 4.0)
- **Format:** Multi-country longitudinal time-series (CSV / API).
- **Key Indicators:** GDP per capita, Logistics Performance Index, Access to Electricity, Urban Population Growth, Carbon Emissions.
- **Use in Placement Preparation:** Cross-country benchmarking, macroeconomic forecasting, and global business expansion cases.

---

## 4. Machine Learning & Commercial Business Datasets

### [DATA-007] UCI Machine Learning Repository
- **Publisher:** University of California, Irvine — Center for Machine Learning and Intelligent Systems
- **URL:** [archive.ics.uci.edu](https://archive.ics.uci.edu/)
- **License:** Open Access (Individual datasets vary, mostly CC-BY 4.0)
- **Benchmark Datasets:**
  - *Online Retail II Dataset:* 1M transactional records for UK giftware retailer (market basket analysis, RFM segmentation, customer lifetime value).
  - *Default of Credit Card Clients:* 30,000 credit records with severe class imbalance (risk scoring, ROC-AUC vs PR-AUC).
  - *Air Quality & Gas Sensor Arrays:* Time-series sensor calibrations.
- **Use in Placement Preparation:** Benchmark datasets for technical coding assessments and machine learning interview questions.

### [DATA-008] Brazilian E-Commerce Public Dataset by Olist
- **Publisher:** Olist / Kaggle
- **URL:** [kaggle.com/datasets/olistbr/brazilian-ecommerce](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
- **License:** CC BY-NC-SA 4.0
- **Format:** Relational SQL schema comprising 9 tables: `orders`, `customers`, `order_items`, `payments`, `reviews`, `products`, `sellers`, `geolocation`.
- **Use in Placement Preparation:** End-to-end Data Analyst portfolio projects: multi-table SQL joins, cohort retention matrices, delivery lead time SLA diagnostics, and Power BI dashboards.
- **Target Leakage Risk:** Customer review score is recorded *after* product delivery; must not be used as an input feature to predict delivery delay.
