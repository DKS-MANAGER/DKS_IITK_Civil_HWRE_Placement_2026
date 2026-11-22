# Case 3: Diagnose Declining Sales Conversion (Test-Ride to Delivery)

> **Scenario Label:** `[HYPOTHETICAL CASE - SYNTHETIC DATA]`  
> **Mandate:** Diagnose and reverse a 22% drop in national test-ride to delivery conversion across Ola Experience Centres.

---

## 1. Problem Statement
Over the past two quarters, Ola Electric's overall sales conversion funnel-specifically the transition from **Completed Test-Ride to Net Delivery**-has dropped precipitously from **36% to 28%** nationwide. Despite a 40% increase in digital marketing spend and record showroom footfalls, unit deliveries have stagnated at ~24,000 units/month. The Founder's Office must pinpoint the root cause of funnel leakage, dissect regional variance, and establish an operational turnaround plan within 30 days.

---

## 2. Clarifying Questions & Boundary Conditions
1. *Is the drop uniform across all vehicle models?* -> No, the S1 Pro and S1 Air conversion is steady at 34%; the decline is heavily concentrated in the mass-market **S1X (2 kWh and 3 kWh)** tier, where conversion fell from 38% to 22%.
2. *Is the drop uniform across geographies?* -> Tier-1 metros (Bengaluru, Delhi, Pune) held flat at ~35%; the collapse occurred in Tier-2 and Tier-3 markets (UP, Bihar, MP, Rajasthan).
3. *Has customer financing interest declined?* -> Financing applications are up 25%, but loan disbursements have dropped sharply.

---

## 3. MECE Issue Tree

```text
                           TEST-RIDE TO DELIVERY LEAKAGE (36% -> 28%)
                                                |
         +--------------------------------------+--------------------------------------+
         |                                                                             |
1. FINANCING & UNDERWRITING FRICTION (70%)                                    2. POST-BOOKING FULFILLMENT & CX (30%)
         |                                                                             |
   +-----+-----+                                                                 +-----+-----+
   |           |                                                                 |           |
REJECTION OF NON-     NBFC TURNAROUND                                            DELIVERY SLA SPIKE    INSURANCE & RTO
BUREAU BUYERS         LATENCY (5-7 Days)                                         - Cancellation due    FRICTION
- CIBIL score < 650   - Buyer fatigue and                                          to 21-day wait      - State portal
  auto-rejected         rival brand conversion                                     - App ETA mismatch    documentation bugs
```

---

## 4. Hypotheses
- **H1:** The primary bottleneck is retail financing rejection in Tier-2/3 cities due to national banks applying rigid Tier-1 bureau credit score thresholds to new-to-credit rural customers.
- **H2:** Long loan underwriting turnaround times (5-7 days) lead to buyer remorse and cancellation before delivery.
- **H3:** Delivery lead times exceeding 21 days due to regional hub transit delays drive customers toward incumbent ICE dealers.

---

## 5. Required Data & Telemetry Sources
1. **Salesforce / CRM Funnel Stage Logs:** Step-by-step conversion timestamps (Test Ride -> Booking -> Loan Application -> Approval -> Disbursement -> Delivery).
2. **Financing Partner Telemetry:** Approval rates, rejection reasons, and turnaround times across all 14 banking and NBFC partners.
3. **Order Cancellation Survey Data:** Direct customer feedback logs for all cancelled pre-orders.

---

## 6. Analysis Methodology
1. **Cohort-Based Funnel Drop-off Analysis:** Segment conversion rates by City Tier, Financing Partner, and Vehicle Variant.
2. **Loss-Tree Decomposition:** Quantify exact units lost at each operational friction gate.
3. **Credit Risk Simulation:** Simulate default risk vs. margin gain of proprietary non-bureau underwriting models.

---

## 7. Quantitative Calculations & Operational Insights

```text
Funnel Decomposition (Monthly S1X Test-Rides in Tier-2/3 = 50,000):
- Historical Funnel (38% Conversion):
  50,000 Test Rides -> 28,500 Bookings (57%) -> 21,375 Loan Approvals (75%) -> 19,000 Deliveries (89% of approved) = 38.0% Net Conversion.

- Current Funnel (22% Conversion):
  50,000 Test Rides -> 27,500 Bookings (55%) -> 13,750 Loan Approvals (50%) -> 11,000 Deliveries (80% of approved) = 22.0% Net Conversion.

Net Deliveries Lost per Month = 19,000 - 11,000 = 8,000 scooters!
Lost Monthly Revenue = 8,000 x Rs. 85,000 (ASP) = Rs. 68.0 Crore.
Lost Gross Margin (at 22% Margin) = Rs. 14.96 Crore / Month.

Root Cause Diagnosis:
1. Financing Approval Collapse: Dropped from 75% to 50% (-25% delta).
   - Reason: National private banks (HDFC, ICICI) auto-reject applicants with no CIBIL score or score < 680.
   - 62% of Tier-2/3 S1X prospective buyers are self-employed or gig-workers with no formal salary slips.
2. Underwriting Turnaround Time (TAT):
   - Average TAT increased from 48 hours to 6.8 days.
   - Cancellation rate during the financing wait state escalated from 6% to 18%.
```

---

## 8. Recommended Solution & Tactical Interventions
1. **Launch Ola FinServices Co-Lending Engine:** Partner with regional NBFCs (Shriram, Cholamandalam, Hero Fincorp) with custom underwriting algorithms utilizing UPI transaction flows, electricity bill payments, and agricultural harvest cycles.
2. **Sub-30-Minute Instant In-Store Digital Sanction:** Integrate Aadhaar e-KYC and Account Aggregator APIs into the Experience Centre tablet app.
3. **Hyper-Local Stock Pre-Allocation:** Pre-dispatch popular colorways to Regional Hubs to guarantee 48-hour delivery upon loan sanction.

---

## 9. Implementation Roadmap (Phased Execution)
- **Days 1-10:** Onboard two specialized rural NBFCs onto the Ola CRM platform; establish risk-sharing first-loss default guarantee (FLDG) of 3%.
- **Days 11-20:** Deploy instant Account Aggregator underwriting on the retail sales app across all Tier-2/3 Experience Centres.
- **Days 21-30:** Train 1,200 store sales executives on non-bureau customer onboarding and financing pitch.

---

## 10. Risks, Unintended Consequences & KPIs
- **Risks:** 
  1. Higher Non-Performing Assets (NPAs) from non-bureau borrowers (Mitigate with MoveOS software vehicle immobilizer for 60+ days payment default).
  2. Dealer sales reps steering customers to high-commission offline financiers (Mitigate with automated app-based loan routing).
- **Key Performance Indicators (KPIs):**
  - Tier-2/3 Test-Ride to Delivery Conversion (Target: >= 35%).
  - Financing Approval Rate for Non-Salaried Applicants (Target: >= 72%).
  - Loan Sanction Turnaround Time (Target: <= 30 minutes).

---

## 11. Executive-Level Presentation & Leadership Memo

```text
EXECUTIVE MEMO: SALES & COMMERCIAL STRATEGY
TO: Bhavish Aggarwal, Founder & CEO
DATE: November 20, 2026
SUBJECT: Reversing S1X Sales Funnel Leakage via Digital Financing Architecture

EXECUTIVE SUMMARY:
The 22% drop in conversion is not a product demand or pricing problem-it is a retail credit bottleneck. Rigid bank underwriting is rejecting 50% of Tier-2/3 S1X buyers. Resolving this unlocks 8,000 lost monthly deliveries (Rs. 68 Cr monthly GMV).

SOLUTION & COMMERCIAL ARCHITECTURE:
1. Deployed Account Aggregator API on retail app: instant bank statement analysis replaces salary slips.
2. Onboarded Shriram Finance & Cholamandalam to underwrite informal-income cohorts.
3. MoveOS Digital Collateral: integrated remote vehicle disablement protocol for chronic delinquency, lowering NBFC credit risk.

FINANCIAL IMPACT:
- Monthly Volume Recovery: +8,000 units/month within 45 days.
- Monthly Gross Profit Recovery: +Rs. 15.0 Crore.
- Customer Loan Approval TAT: Slashed from 6.8 days to 25 minutes.
```
