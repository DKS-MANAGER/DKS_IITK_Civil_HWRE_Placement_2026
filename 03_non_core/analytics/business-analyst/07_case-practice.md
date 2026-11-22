# 07. Business Analyst: Master Bank of Synthetic Business Cases

> **Standard:** Complete problem statement, baseline assumptions, detailed data table, MECE issue tree, step-by-step mathematical calculations, executive recommendations, potential risks, and implementation KPIs.

---

## Case 1: Diagnosing Declining Profitability in an E-Commerce Marketplace

### 1.1 Problem Statement & Assumptions
*ShopSwift*, a high-growth Indian online marketplace, observed that despite a 15% YoY expansion in Gross Merchandise Value (GMV) to 100 Crore INR, Operating Profit plummeted from +6.0 Crore to -1.2 Crore INR. The leadership tasks you with isolating the root cause and delivering an operational turnaround plan.

### 1.2 Data Given
| Metric | Year 1 (Base) | Year 2 (Current) | Change |
| :--- | :--- | :--- | :--- |
| **Gross Merchandise Value (GMV)** | ₹86.96 Cr | ₹100.00 Cr | +15.0% |
| **Merchant Take Rate** | 15.0% | 13.0% | -200 bps |
| **Gross Revenue** | ₹13.04 Cr | ₹13.00 Cr | -0.3% |
| **Payment Gateway & Tech Fees** | ₹1.30 Cr | ₹1.50 Cr | +15.4% |
| **Fulfillment & Logistics Cost** | ₹2.60 Cr | ₹4.20 Cr | +61.5% |
| **Performance Marketing (CAC)** | ₹3.14 Cr | ₹5.30 Cr | +68.8% |
| **Fixed G&A / Salaries** | ₹3.00 Cr | ₹3.20 Cr | +6.7% |
| **Operating Profit (EBITDA)** | **+₹3.00 Cr** | **-₹1.20 Cr** | **Deficit** |
| **Order Volume** | 1,000,000 | 1,400,000 | +40.0% |
| **Average Order Value (AOV)** | ₹869.60 | ₹714.28 | -17.9% |
| **Return / RTO Rate** | 10.0% | 22.0% | +1200 bps |

### 1.3 MECE Issue Tree
```text
Declining Profitability
├── Topline Stagnation
│   ├── Pricing: Merchant Take Rate discounted from 15% to 13%
│   └── Basket Size: AOV declined 17.9% (cheap low-margin goods acquired)
└── Cost Explosion
    ├── Variable Logistics: RTO return rate spiked from 10% to 22% (308,000 failed deliveries)
    ├── Customer Acquisition: Performance ad spend surged 68.8% on low-intent channels
    └── Fixed Overheads: Controlled (+6.7% inflationary growth)
```

### 1.4 Step-by-Step Calculations
1. **Topline Breakdown:** Revenue was completely flat (₹13.00 Cr vs ₹13.04 Cr) because commercial sales discounted take rate by 200 bps to chase GMV volume.
2. **The RTO Spike:** In Year 2, out of 1.4M orders, $1,400,000 \times 0.22 = 308,000$ were returned to origin. ShopSwift absorbs ₹70 forward freight + ₹65 reverse freight = ₹135 per returned order without earning a rupee of take rate! Dead logistics cost on RTO $= 308,000 \times ₹135 = ₹4.16\text{ Cr}$.
3. **Marketing Drain:** Marketing spend rose ₹2.16 Cr to acquire low-value, cash-on-delivery users with 45% return propensities.

### 1.5 Recommendations, Risks & KPIs
- **Recommendations:** (1) Restrict COD payment option for high-RTO postal codes or mandate a ₹50 non-refundable digital booking deposit, (2) Restore merchant take rates to 15% on fashion and 16% on high-return categories to co-share reverse freight.
- **Risks:** 10% potential drop in gross GMV volume as low-intent COD buyers churn.
- **KPIs to Track:** Net Delivery Success Rate (Target: $>88\%$), Contribution Margin 2 per Order (Target: $>₹35$), Cash-on-Delivery to Prepaid Ratio.

---

## Case 2: Improving Customer Retention in a B2B SaaS Platform

### 2.1 Problem Statement & Assumptions
*CloudDesk*, an enterprise helpdesk SaaS company, noticed its Monthly Net Revenue Retention (NRR) dropped from 118% to 92% over 6 months, while monthly logo churn surged from 1.2% to 3.8%. Average contract value is $24,000/year ($2,000/month). Total customer base: 1,000 enterprise accounts.

### 2.2 Data Given
| Customer Cohort | Account Count | Onboarding TAT | 90-Day Feature Adoption | Monthly Churn Rate |
| :--- | :--- | :--- | :--- | :--- |
| **Self-Serve SMB (<20 seats)** | 450 | 3 Days | 28% | 5.2% |
| **Mid-Market (20–100 seats)** | 350 | 18 Days | 52% | 3.4% |
| **Enterprise (>100 seats)** | 200 | 45 Days | 81% | 1.1% |

### 2.3 MECE Issue Tree
```text
Net Revenue Retention Decline
├── Churn Surge (Logo Loss)
│   ├── SMB Segment: Low feature adoption (28%) leading to rapid cancellation
│   └── Mid-Market Segment: Long onboarding TAT (18 days) causing buyer remorse
└── Contraction vs Expansion
    ├── Lack of Account Expansion (Upsell / Seat Expansion stalled)
    └── Plan Downgrades due to unused purchased seat licenses
```

### 2.4 Mathematical Calculations
1. **Financial Impact:** 3.8% monthly churn across 1,000 accounts $= 38\text{ lost accounts/month}$. Monthly revenue lost $= 38 \times \$2,000 = \$76,000/\text{month}$ ($\$912,000$ annualized ARR leak).
2. **Root Cause Analysis:** SMB accounts have 5.2% monthly churn because they lack dedicated customer success managers. Accounts that adopt $\ge 3$ core features within 14 days experience an 82% lower churn rate (0.9% vs 5.2%).
3. **Onboarding Lag:** Mid-market accounts take 18 days to configure email routing; 40% of users drop off during integration.

### 2.5 Recommendations, Risks & KPIs
- **Recommendations:** (1) Implement an automated in-app guided product tour and webhook checklist targeting 3 core integrations within 7 days, (2) Restructure CS team: assign proactive digital CSMs triggered when account weekly active seats drop below 50%.
- **Risks:** Increased customer success headcount expense ($\approx \$180,000/\text{year}$).
- **KPIs to Track:** Time-to-Value (TTV $<7$ days), 90-Day Feature Adoption Rate ($>65\%$), Net Revenue Retention ($>110\%$).

---

## Case 3: Reducing Operating Costs in a 3PL Warehouse & Logistics Network

### 3.1 Problem Statement & Assumptions
*LogiCore*, a national third-party logistics provider, operates 5 regional distribution centers (DCs). Operating expenses rose 28% YoY while processed carton volume grew only 8%. Operating margin declined from 14% to 5%.

### 3.2 Data Given
| Distribution Center | Monthly Cartons | Labor Hours | Overtime % | Cost per Carton | Picking Accuracy |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **DC North (Delhi)** | 400,000 | 32,000 | 26% | ₹48.50 | 97.2% |
| **DC West (Mumbai)** | 350,000 | 25,000 | 18% | ₹42.00 | 98.6% |
| **DC South (Bengaluru)**| 300,000 | 18,000 | 6% | ₹34.00 | 99.4% |
| **DC East (Kolkata)** | 200,000 | 21,000 | 32% | ₹56.00 | 95.8% |
| **DC Central (Nagpur)**| 150,000 | 10,000 | 8% | ₹36.00 | 99.1% |

### 3.3 Calculations & Diagnosis
1. **Benchmark Variance:** Best-in-class DC South processes 16.67 cartons/labor-hour at ₹34.00. DC East processes only 9.52 cartons/labor-hour at ₹56.00 (+64.7% cost variance!).
2. **Overtime Penalty:** DC North and DC East run $>25\%$ overtime hours. Overtime labor is billed at $1.5\text{x}$ base hourly rate (₹240/hr vs ₹160/hr).
3. **Error Rework:** In DC East, a 95.8% picking accuracy generates $200,000 \times 0.042 = 8,400$ mis-picked orders monthly. Rework and reverse freight cost ₹320 per error, burning ₹26.88 Lakhs monthly.
4. **Savings Potential:** Bringing DC East and DC North to DC South's benchmark efficiency would generate ₹68 Lakhs in monthly operating savings (₹8.16 Cr annually).

### 3.4 Recommendations & KPIs
- **Recommendations:** (1) Implement zone batch-picking algorithms and barcode scan verification to lift accuracy to 99%, (2) Shift to a staggered 3-shift roster to eliminate overtime premiums.
- **KPIs to Track:** Cost per Carton Processed (Target: $<₹38$), Picking Accuracy Rate ($>99.2\%$), Overtime Hours as % of Total ($<10\%$).

---

## Case 4: Improving Sales Conversion Funnel in a D2C Health Brand

### 4.1 Problem Statement & Assumptions
*NutriVital*, a direct-to-consumer health supplement brand, drives 500,000 monthly website visits via Meta and Google Search ads (Monthly budget: ₹1.5 Cr). However, site-wide visitor-to-order conversion rate sits at 1.4%, well below the industry benchmark of 2.8%.

### 4.2 Data Given
| Funnel Stage | Monthly Visitors | Step Conversion | Benchmark | Absolute Drop-Off |
| :--- | :--- | :--- | :--- | :--- |
| **1. Ad Landing Page** | 500,000 | - | - | - |
| **2. Product Detail Page** | 220,000 | 44.0% | 55.0% | 280,000 |
| **3. Add to Cart** | 44,000 | 20.0% | 25.0% | 176,000 |
| **4. Initiate Checkout** | 17,600 | 40.0% | 60.0% | 26,400 |
| **5. Order Completed** | 7,000 | 39.8% | 75.0% | 10,600 |

### 4.3 Calculations & Diagnosis
1. **The Biggest Bottleneck:** Step 4 to 5 (Initiate Checkout $\rightarrow$ Order Completed) has the most severe leak: 39.8% vs 75.0% benchmark. 10,600 high-intent shoppers abandon the checkout page!
2. **Revenue Lost:** At ₹1,800 AOV, closing the checkout gap to benchmark (75% of 17,600 = 13,200 orders) would yield an additional 6,200 orders monthly $= ₹1.116\text{ Cr}$ in incremental monthly revenue without spending an additional rupee on ads!
3. **Root Cause:** Analysis reveals checkout page mandates a 12-field registration form before showing shipping costs, and surprises users with a ₹120 delivery fee on orders below ₹2,000.

### 4.4 Recommendations & KPIs
- **Recommendations:** (1) Implement 1-click OTP login (Shopify / Fast checkout) eliminating mandatory passwords, (2) Offer free shipping threshold at ₹1,499 with upfront transparency, (3) Automated WhatsApp cart recovery notifications at 1 hr and 24 hrs.
- **KPIs to Track:** Checkout-to-Order Conversion ($>70\%$), Cart Abandonment Rate ($<65\%$), Blended Blended CAC.

---

## 5. Case 5: Supply-Chain Bottleneck & Cycle Time Reduction in Manufacturing

### 5.1 Problem Statement & Assumptions
*PrecisionAuto*, an automotive components manufacturer, experiences customer delivery delays on fuel injector assemblies. Customer order-to-delivery lead time has expanded from 14 days to 29 days, triggering contractual late-delivery penalties of ₹45 Lakhs per quarter.

### 5.2 Process Mapping Data
| Process Step | Station Capacity (units/day) | Actual Throughput (units/day) | WIP Inventory (units) | Cycle Time |
| :--- | :--- | :--- | :--- | :--- |
| **1. Precision CNC Machining** | 1,200 | 1,050 | 2,100 | 2.0 Days |
| **2. Ultrasonic Chemical Cleaning**| 1,500 | 1,050 | 500 | 0.5 Days |
| **3. Heat Treatment & Hardening** | 800 | 780 | 6,240 | 8.0 Days |
| **4. Laser Quality Inspection** | 1,100 | 780 | 1,560 | 2.0 Days |
| **5. Packaging & Palletizing** | 1,400 | 780 | 780 | 1.0 Days |

### 5.3 Little's Law Analysis & Bottleneck Identification
1. **The Bottleneck:** Step 3 (Heat Treatment & Hardening) has a maximum capacity of only 800 units/day. The entire plant's throughput is constrained to 780 units/day.
2. **Work-In-Progress Pileup:** Upstream stations produce 1,050 units/day, creating an inventory pileup of 6,240 units waiting outside the heat treatment furnaces.
3. **Lead Time Calculation (Little's Law):** $\text{Lead Time} = \frac{\text{Total WIP}}{\text{Throughput}} = \frac{11,180\text{ units}}{780\text{ units/day}} = \mathbf{14.3\text{ days of internal queue delay}}$ before transit.

### 5.4 Recommendations & KPIs
- **Recommendations:** (1) Outsource 300 units/day of rough heat treatment to certified external vendors immediately, (2) Rebalance CNC scheduling to match furnace pull rate (Kanban pull system), eliminating 4,500 units of idle WIP.
- **KPIs to Track:** Manufacturing Cycle Efficiency (MCE), Overall Equipment Effectiveness (OEE on furnaces $>85\%$), Order-to-Delivery Lead Time ($<14$ days).

---

## 6. Case 6: Improving Service Turnaround Time (TAT) in Fintech Loan Approval

### 6.1 Problem Statement & Assumptions
*QuickLoan*, a digital MSME lending platform, receives 10,000 monthly business loan applications. Loan approval TAT takes an average of 9.5 business days. 34% of approved applicants accept competitor offers due to faster disbursement.

### 6.2 Data Given
| SLA Stage | Mean TAT | Drop-off % | Primary Cause of Delay |
| :--- | :--- | :--- | :--- |
| **1. Document Upload & KYC** | 1.2 Days | 14% | Unclear GST/Bank statement scans |
| **2. Financial Risk Assessment** | 4.8 Days | 8% | Manual bank statement spread analysis |
| **3. Credit Committee Review** | 2.5 Days | 12% | Batched twice-weekly manual approvals |
| **4. Loan Agreement Sign-off** | 1.0 Days | 34% | Drop-off to faster competitors |

### 6.3 Calculations & Turnaround Strategy
1. **Bottleneck Isolation:** Stage 2 (4.8 days) and Stage 3 (2.5 days) consume 7.3 out of 9.5 days (76.8% of total TAT).
2. **Automation Opportunity:** 70% of loans are small-ticket ($<\text{₹}10\text{ Lakhs}$). Deploying an automated Account Aggregator (AA) API integration can parse GST returns and bank statements algorithmically in $<5\text{ minutes}$.
3. **Revenue Impact:** Reducing TAT to 48 hours is projected to recover 50% of the 34% lost applicants: $10,000 \times 0.66 \text{ eligible} \times 0.34 \text{ drop} \times 0.50 \text{ recovery} = 1,122$ incremental funded loans monthly.

### 6.4 Recommendations & KPIs
- **Recommendations:** (1) Replace manual PDF uploads with RBI Account Aggregator framework, (2) Establish straight-through processing (STP) rules for loans $<₹10$ Lakhs with credit scores $>750$.
- **KPIs to Track:** Straight-Through-Processing (STP) Rate ($>50\%$), Average Loan Decision TAT ($<48\text{ hrs}$), Offer Acceptance Rate ($>80\%$).

---

## 7. Case 7: Evaluating a Product Launch — B2B SaaS Tiered Feature Strategy

### 7.1 Problem Statement & Assumptions
*DevTrack*, an agile project tracking platform with 5,000 paying business clients paying $50/user/month (average 10 users per client = $500/month, $30M ARR), is considering launching an "Enterprise AI Insights" add-on priced at $20/user/month. Management wants to know: should they launch it as an add-on or bundle it into a new Premium Tier priced at $65/user/month?

### 7.2 Financial Modeling Data
- Development & Infrastructure Cost: $1.2M upfront, $300k/year cloud GPU inference.
- **Scenario A (Add-on at $20/seat):** Estimated 15% adoption across current client base.
- **Scenario B (New $65 Tier with bundling):** 35% of clients migrate to the $65 tier; 5% of clients downgrade or cancel due to perceived complexity.

### 7.3 Step-by-Step Calculations
1. **Scenario A (Add-On):**
   - Adopting clients: $5,000 \times 0.15 = 750\text{ clients}$.
   - Incremental ARR: $750 \times 10\text{ seats} \times \$20 \times 12\text{ months} = \mathbf{\$1,800,000/\text{year}}$.
   - Net Profit (Year 1): $\$1.8M - \$1.2M - \$0.3M = \mathbf{+\$300,000}$.
2. **Scenario B (Bundled Premium Tier):**
   - Upgrading clients: $5,000 \times 0.35 = 1,750\text{ clients}$.
   - Incremental ARR from upgrades: $1,750 \times 10 \times (\$65 - \$50) \times 12 = \$3,150,000$.
   - Churn loss from disgruntled clients: $5,000 \times 0.05 = 250\text{ lost clients} \times \$500 \times 12 = -\$1,500,000$.
   - Net Incremental ARR: $\$3,150,000 - \$1,500,000 = \mathbf{\$1,650,000/\text{year}}$.
3. **Strategic Conclusion:** Scenario A generates higher net revenue with zero cannibalization or churn risk.

### 7.4 Recommendations & KPIs
- **Recommendations:** Launch as an unbundled modular add-on at $20/seat with a 30-day free trial for existing customers.
- **KPIs to Track:** Add-on Attach Rate ($>15\%$), Feature Activation Rate ($>70\%$), Net New ARR.

---

## 8. Case 8: Working Capital Optimization & Cash Conversion Cycle

### 8.1 Problem Statement & Assumptions
*BuildPro*, an industrial equipment distributor with annual sales of ₹365 Crore (₹1 Crore/day) and Cost of Goods Sold (COGS) of ₹273.75 Crore (75% of sales, ₹75 Lakhs/day), faces a severe liquidity crunch. The Board demands a 30-day reduction in Cash Conversion Cycle (CCC) to unlock cash without taking bank debt.

### 8.2 Baseline Working Capital Data
| Working Capital Component | Balance Sheet Amount | Baseline Days | Industry Benchmark |
| :--- | :--- | :--- | :--- |
| **Accounts Receivable (AR)** | ₹75.00 Cr | 75.0 Days | 45.0 Days |
| **Inventory** | ₹67.50 Cr | 90.0 Days | 60.0 Days |
| **Accounts Payable (AP)** | ₹33.75 Cr | 45.0 Days | 60.0 Days |
| **Cash Conversion Cycle (CCC)** | - | **120.0 Days** | **45.0 Days** |

### 8.3 Calculations & Cash Liberation Model
1. **Baseline CCC:**
   $$\text{CCC} = \text{DSO} + \text{DIO} - \text{DPO} = 75 + 90 - 45 = \mathbf{120\text{ Days}}$$
2. **Action Plan to Reduce CCC by 35 Days:**
   - **Reduce DSO by 15 Days (from 75 to 60):** Enforce strict credit limits and offer 2/10 Net 30 early payment discounts. Cash unlocked $= 15 \times \text{Sales/day} = 15 \times ₹1.0\text{ Cr} = \mathbf{₹15.00\text{ Cr}}$.
   - **Reduce DIO by 15 Days (from 90 to 75):** Liquidate non-moving SKUs and adopt Just-in-Time inventory. Cash unlocked $= 15 \times \text{COGS/day} = 15 \times ₹0.75\text{ Cr} = \mathbf{₹11.25\text{ Cr}}$.
   - **Expand DPO by 5 Days (from 45 to 50):** Renegotiate supplier credit terms from Net 45 to Net 50. Cash preserved $= 5 \times ₹0.75\text{ Cr} = \mathbf{₹3.75\text{ Cr}}$.
3. **Total Working Capital Cash Unlocked:**
   $$\text{Total Cash Liberated} = ₹15.00\text{ Cr} + ₹11.25\text{ Cr} + ₹3.75\text{ Cr} = \mathbf{₹30.00\text{ Crore in Liquid Cash!}}$$
   Achieved CCC $= 60 + 75 - 50 = \mathbf{85\text{ Days}}$ (35-day reduction).

### 8.4 Recommendations & KPIs
- **Recommendations:** (1) Implement automated ERP invoicing upon dispatch to eliminate 5-day billing delays, (2) Rationalize bottom 15% slow-moving inventory items.
- **KPIs to Track:** Days Sales Outstanding (Target: $<60$), Days Inventory Outstanding ($<75$), Cash Flow from Operations.
