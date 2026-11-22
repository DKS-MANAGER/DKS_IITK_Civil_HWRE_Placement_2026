# Financial Forecasting, DCF Valuation & 3-Statement Modeling

> **Core Financial Frameworks:** 3-Statement Integration, Working Capital Cycles, Gigafactory DCF.

---

## 1. The 3-Statement Integration Framework

```text
INCOME STATEMENT:
Revenue -> COGS -> Gross Margin -> SG&A -> Operating EBITDA -> D&A -> EBIT -> Interest -> Tax -> Net Income (PAT)
    |                                                |                                                |
    +--- (Depreciation non-cash add-back) ----------+                                                |
    |                                                                                                 |
    v                                                                                                 v
CASH FLOW STATEMENT:
Net Income + Depreciation [-] Change in Working Capital (Receivables, Inventory, Payables) = CFO
[-] Capex (Gigafactory tooling, robotic assembly cells) = Free Cash Flow to Firm (FCFF)
[+] Net Debt Issued / Repaid = Cash Flow from Financing (CFF)
    |
    v  (Ending Cash Balance)
BALANCE SHEET:
Cash Balance + Inventory + Accounts Receivable + Fixed Assets (PP&E) = Total Assets
Accounts Payable + Short/Long Term Debt + Shareholder Equity = Total Liabilities & Equity
```

---

## 2. Discounted Cash Flow (DCF) Valuation Parameters

To evaluate strategic investments (e.g. Gigafactory Phase 2 expansion):

$$FCFF_t = \text{EBIT}_t \times (1 - t) + \text{Depreciation}_t - \text{CapEx}_t - \Delta \text{NWC}_t$$

$$\text{Enterprise Value} = \sum_{t=1}^{n} \frac{FCFF_t}{(1 + WACC)^t} + \frac{\text{Terminal Value}}{(1 + WACC)^n}$$

### Working Capital Cycle Optimization
$$\text{Cash Conversion Cycle (CCC)} = \text{DIO} + \text{DSO} - \text{DPO}$$
- **Days Inventory Outstanding (DIO):** Target = 20 days (lean cell & component stock).
- **Days Sales Outstanding (DSO):** Target = 3 days (D2C retail financing settles in 72 hours).
- **Days Payables Outstanding (DPO):** Target = 60 days (Tier-1 automotive supplier credit terms).
- **Resulting CCC:** $20 + 3 - 60 = -37\text{ days}$ (Negative Working Capital creates internal cash float).
