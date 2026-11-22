# Practical Consulting Case 03: Legacy Mainframe to Guidewire Data Migration

## Source-to-Target Data Mapping, ETL Transformation Logic, and Cutover Strategy



---



## 1. Migration Challenge & Scope



An established Nordic insurer is decommissioning its 35-year-old IBM Mainframe (COBOL / VSAM / DB2) core policy system and migrating 850,000 active property policies to **Guidewire PolicyCenter**.



As the IT Business Analyst on LTIMindtree's core transformation team, you are responsible for defining the **Source-to-Target Mapping (STTM)**, data cleansing transformations, and reconciliation rules.



---



## 2. Core Source-to-Target Data Mapping Specification



| Legacy Source Table (DB2) | Legacy Field Name | Legacy Data Type | Target Guidewire Entity | Target Field Name | Target Data Type | Transformation & Cleansing Business Logic |

| :--- | :--- | :--- | :--- | :--- | :--- | :--- |

| `POL_MST` | `POL_NO_TXT` | `CHAR(16)` | `Policy` | `PolicyNumber` | `varchar(30)` | Trim whitespace. Add country prefix: `'DK-' || TRIM(POL_NO_TXT)`. |

| `POL_MST` | `EFF_DT_NUM` | `DECIMAL(8,0)` (YYYYMMDD) | `PolicyPeriod` | `PeriodStart` | `datetime` | Parse integer `YYYYMMDD` to ISO 8601 UTC timestamp `YYYY-MM-DD 00:00:00`. |

| `POL_MST` | `EXP_DT_NUM` | `DECIMAL(8,0)` (YYYYMMDD) | `PolicyPeriod` | `PeriodEnd` | `datetime` | Parse integer `YYYYMMDD` to ISO 8601 UTC timestamp `YYYY-MM-DD 23:59:59`. |

| `POL_MST` | `POL_STAT_CD` | `CHAR(2)` | `PolicyPeriod` | `Status` | `TypeKey (PolicyStatus)` | Map codes: `'AC'` -> `Bound`, `'CX'` -> `Canceled`, `'EX'` -> `Expired`. If unmapped, default to `Draft` and flag for review. |

| `PREM_DTL` | `ANNL_PRM_AMT` | `DECIMAL(11,2)` | `PolicyLine` | `TotalGrossPremium` | `currency` | Currency conversion if non-DKK. Validate that `TotalGrossPremium = SUM(CoveragePremium)`. |

| `CUST_MST` | `TAX_ID_NUM` | `CHAR(10)` | `CompanyOrPerson` | `TaxID` | `varchar(30)` | Validate Nordic National Identification (CPR) checksum algorithm (modulus 11). |



---



## 3. Data Cleansing & Reconciliations



### 1. Data Validation Failures (Orphan Records):

- Legacy databases often lack foreign key enforcement. A policy record may reference a `CUST_ID` that does not exist in `CUST_MST`.

- **Handling Rule**: Route to an exception holding table. Generate an automated batch alert for business data stewards. Do not ingest into Guidewire without an assigned legal owner.



### 2. Financial Balance Reconciliation:

- Total unearned premium reserves across all active policies in the source DB2 database must match the total balance in Guidewire PolicyCenter to within **€0.00 variance**.

