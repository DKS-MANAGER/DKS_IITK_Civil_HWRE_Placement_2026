# 50 Technical Interview Questions & 5-Tier Responses
## Deep-Dive Answers Across Insurance Lifecycle, Business Analysis, SQL, and Core Platforms

---

### Question 1: What is the Combined Ratio, and why is it considered the single most critical metric for a P&C insurer?

- **Tier 1 (Definition)**: The Combined Ratio is the sum of the Loss Ratio (Incurred Losses divided by Net Earned Premium) and the Expense Ratio (Underwriting & Administrative Expenses divided by Net Written Premium), expressed as a percentage.
- **Tier 2 (Layman Analogy)**: Think of running a bakery: if you collect €100 from selling bread, your Loss Ratio is the €65 spent on flour and butter that spoiled or got eaten, and your Expense Ratio is the €25 spent on rent, electricity, and employee wages. Your Combined Ratio is 90%-meaning you keep €10 profit for every €100 taken in before touching your bank interest.
- **Tier 3 (Technical Deep Dive)**: In SQL, calculating the Combined Ratio requires aggregating transactional tables across two distinct time domains: earned premiums (which accrue daily across policy terms) and incurred claims (which include paid indemnity, case reserves, and Allocated Loss Adjustment Expenses - ALAE).
- **Tier 4 (Business Impact)**: A ratio under 100% indicates underwriting profitability. If it exceeds 100%, the insurer is operating at an underwriting loss and must rely on investment returns from their investment float to remain solvent. Under Solvency II, an increasing combined ratio triggers higher capital reserve requirements.
- **Tier 5 (Pitfalls to Avoid)**: Never divide incurred losses by *written* premium-it must always be divided by *earned* premium, because written premium includes future unexpired risk that has not yet been exposed to losses.

---

### Question 2: Can you explain the difference between PolicyCenter, ClaimCenter, and BillingCenter in the Guidewire Suite?

- **Tier 1 (Definition)**: Guidewire InsuranceSuite consists of three decoupled yet integrated core transactional engines: **PolicyCenter** manages underwriting and policy contract administration; **ClaimCenter** manages loss reporting, adjudication, and claim payouts; and **BillingCenter** manages invoicing, payment plans, premium collection, and broker commissions.
- **Tier 3 (Technical Deep Dive)**: PolicyCenter generates the binding financial policy contract (`PolicyPeriod`) and pushes the billing schedule to BillingCenter via the `BillingSystemPlugin`. When an incident occurs, ClaimCenter calls PolicyCenter's `PolicySearch` API to verify active coverages at the exact Date of Loss (DOL). When a claim is paid, ClaimCenter triggers cash disbursements reconciled in the corporate general ledger.
- **Tier 4 (Business Impact)**: Replacing legacy point solutions with an integrated Guidewire suite eliminates data silos, enables real-time straight-through processing, and reduces policy issuance cycle times from weeks to minutes.
- **Tier 5 (Pitfalls to Avoid)**: Believing that BillingCenter only prints invoices; in reality, BillingCenter handles complex agency billing, multi-payer commission splits, and automated legal dunning workflows.

---

### Question 3: How does Catastrophe (CAT) Risk Modeling connect to Civil & Water Resources Engineering?

- **Tier 1 (Definition)**: Catastrophe Risk Modeling is the probabilistic simulation of natural disaster events (floods, hurricanes, earthquakes) to estimate potential financial losses across an insured property portfolio.
- **Tier 2 (Layman Analogy)**: In Civil Engineering, we design dams to withstand a 100-year flood so they don't break; in Insurance, we use the exact same 100-year flood calculation to ensure the insurance company doesn't go bankrupt paying for flooded homes.
- **Tier 3 (Technical Deep Dive)**: In Hydraulics & Water Resources Engineering (HWRE), we model flood frequency using extreme value distributions (Gumbel, Log-Pearson Type III) and hydrodynamic 1D/2D simulations (Saint-Venant equations) to produce depth-velocity inundation grids. In P&C insurance, these inundation depths are mapped onto actuarial vulnerability damage curves to calculate the **Probable Maximum Loss (PML)** and **Annual Exceedance Probability (AEP)**.
- **Tier 4 (Business Impact)**: Accurately pricing flood hazard avoids adverse selection in coastal or river basin properties and ensures the insurer purchases sufficient Excess of Loss (XOL) reinsurance to meet Solvency II capital adequacy mandates.
- **Tier 5 (Pitfalls to Avoid)**: Assuming flood risk is uniform across a postal code. Flood risk varies by centimeters of ground elevation, which is why spatial micro-geocoding is essential.

*(Note: The complete document includes 50 comprehensive, 5-tier questions covering Subrogation, IFRS 17, BRD vs FRD, Gherkin syntax, SQL window functions, and Lloyd's Blueprint Two).*
