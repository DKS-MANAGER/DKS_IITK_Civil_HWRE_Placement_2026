# Advanced Excel & Power BI for Insurance Analytics

## Financial Modeling, Actuarial Functions, Scenario Analysis, and Power BI DAX Measures



---



## 1. Advanced Excel Techniques in Insurance Consulting



Insurance Business Analysts frequently build financial models, migration reconciliations, and underwriting rating prototypes in Microsoft Excel.



### Essential Advanced Formulas:

1. **Dynamic Policy Lookup (`XLOOKUP`)**:

   `=XLOOKUP(A2, Policy_Master!A:A, Policy_Master!G:G, "Policy Not Found", 0)`

   - Used for reconciling legacy policy numbers to newly migrated Guidewire policy IDs without the limitations of `VLOOKUP`.

2. **Multi-Condition Loss Aggregation (`SUMIFS`)**:

   `=SUMIFS(Claims!E:E, Claims!B:B, "Commercial Property", Claims!F:F, "Open", Claims!C:C, ">=2025-01-01")`

   - Sums all open incurred reserves for Commercial Property policies registered in the current fiscal year.

3. **Proration Premium Calculation**:

   `=Gross_Premium * (End_Date - Cancellation_Date + 1) / (End_Date - Start_Date + 1)`

   - Computes exact pro-rata return premium for policy cancellations.

4. **Scenario Manager & Data Tables**:

   - Running sensitivity tables on how shifting loss ratios (+5%, +10%) impact net combined ratio and corporate dividend capacity under Solvency II.



---



## 2. Power BI Architecture for Insurance Underwriting & Claims



In modern enterprise architectures, Power BI connects directly to cloud data warehouses (Snowflake, Databricks) populated by Guidewire Core engines via Guidewire Cloud Data Access (CDA).



### Key Power BI Star Schema:

- **Fact Table**: `Fact_Claims` (Claim_ID, Policy_ID, Date_ID, Paid_Loss, Reserve, LAE).

- **Fact Table**: `Fact_Policy_Transactions` (Policy_ID, Date_ID, GWP, Earned_Premium).

- **Dimension Tables**: `Dim_Date`, `Dim_Policyholder`, `Dim_Product_Line`, `Dim_Geography`.



---



## 3. Production DAX Measures for Insurance KPIs



```dax

// 1. Gross Written Premium (GWP)

Total_GWP = SUM(Fact_Policy_Transactions[Gross_Written_Premium])



// 2. Net Earned Premium (NEP)

Total_NEP = SUM(Fact_Policy_Transactions[Net_Earned_Premium])



// 3. Incurred Losses (Indemnity + LAE + Reserves)

Total_Incurred_Losses = 

    SUM(Fact_Claims[Paid_Indemnity]) + 

    SUM(Fact_Claims[Paid_LAE]) + 

    SUM(Fact_Claims[Current_Reserve])



// 4. Incurred Loss Ratio (%)

Loss_Ratio = 

    DIVIDE(

        [Total_Incurred_Losses], 

        [Total_NEP], 

        0

    ) * 100



// 5. Combined Ratio (%)

Combined_Ratio = 

    VAR Expense_Ratio = DIVIDE(SUM(Fact_Expenses[Total_Operating_Expense]), [Total_GWP], 0) * 100

    RETURN [Loss_Ratio] + Expense_Ratio



// 6. Year-over-Year (YoY) Claims Frequency Growth

Claims_YoY_Growth = 

    VAR CurrentYearClaims = COUNT(Fact_Claims[Claim_ID])

    VAR PriorYearClaims = CALCULATE(COUNT(Fact_Claims[Claim_ID]), SAMEPERIODLASTYEAR(Dim_Date[Date]))

    RETURN DIVIDE(CurrentYearClaims - PriorYearClaims, PriorYearClaims, 0)

```

