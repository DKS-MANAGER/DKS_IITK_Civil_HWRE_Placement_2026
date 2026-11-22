# 03. Business Analyst: Commercial Knowledge, Unit Economics & Industry Business Models

> **Focus:** P&L decomposition, financial mechanics, unit economics, business model archetypes, and KPI trees.
> **Standard References:** Provost & Fawcett [SRC-008], Victor Cheng [SRC-013], Barbara Minto [SRC-012].

---

## 1. P&L Mechanics & Profitability Decomposition

### 1.1 Income Statement Fundamentals
- **Revenue (Topline):** Gross Billings minus Discounts, Returns, and Allowances = Net Revenue.
- **Cost of Goods Sold (COGS):** Direct costs attributable to product/service delivery (server hosting for SaaS, raw materials/freight for D2C).
- **Gross Profit:** $\text{Gross Profit} = \text{Net Revenue} - \text{COGS}$.
  - $\text{Gross Margin (\%)} = \frac{\text{Gross Profit}}{\text{Net Revenue}} \times 100$.
- **Operating Expenses (OPEX):**
  - Sales & Marketing (S&M): Paid ads, performance marketing, sales commissions.
  - Research & Development (R&D): Engineering salaries, software tooling, testing.
  - General & Administrative (G&A): Legal, HR, office overhead, executive compensation.
- **EBITDA:** Earnings Before Interest, Taxes, Depreciation, and Amortization.
  $$\text{EBITDA} = \text{Gross Profit} - \text{OPEX}$$
- **Operating Margin:** $\frac{\text{EBIT}}{\text{Revenue}} \times 100$.
- **Net Profit (Bottomline):** $\text{EBIT} - \text{Interest} - \text{Taxes}$.

---

## 2. Unit Economics Across Commercial Business Models

### 2.1 Software-as-a-Service (SaaS) Archetype
- **Revenue Driver:** Monthly Recurring Revenue (MRR) / Annual Recurring Revenue (ARR).
- **Net Retention Rate (NRR):** Measures revenue expansion from existing cohorts.
  $$NRR = \frac{\text{Starting MRR} + \text{Expansion} - \text{Contraction} - \text{Churn}}{\text{Starting MRR}} \times 100$$
  *Benchmark:* Enterprise SaaS > 115-120%; SMB SaaS > 95-100%.
- **Customer Lifetime Value (LTV):**
  $$LTV = \frac{ARPU \times \text{Gross Margin (\%)}}{\text{Monthly Churn Rate}}$$
- **Rule of 40:** $\text{Year-over-Year Revenue Growth (\%)} + \text{EBITDA Margin (\%)} \ge 40\%$.

### 2.2 E-Commerce & Marketplace Archetype
- **Gross Merchandise Value (GMV):** Total sales volume across the platform.
- **Take Rate (Monetization Rate):** Revenue divided by GMV (typically 10-25%).
- **Contribution Margin (CM):**
  - **CM1:** Revenue minus Product Costs / Payment Gateway fees.
  - **CM2:** CM1 minus Direct Fulfillment & Warehousing costs.
  - **CM3:** CM2 minus Direct Performance Marketing.

---

## 3. Executive KPI Tree Structuring (MECE Decomposition)

To diagnose any business metric drop (e.g., "Revenue declined 12% MoM"), build a mutually exclusive, collectively exhaustive (MECE) tree:

```text
Revenue
├── B2C Orders
│   ├── Active Users
│   │   ├── New Users (Traffic x Landing Page Conversion)
│   │   └── Returning Users (Cohort Size x Retention Rate)
│   └── Order Frequency (Orders per Active User)
└── Average Order Value (AOV)
    ├── Units per Transaction (Basket Size)
    └── Average Item Selling Price (ASP)
```
