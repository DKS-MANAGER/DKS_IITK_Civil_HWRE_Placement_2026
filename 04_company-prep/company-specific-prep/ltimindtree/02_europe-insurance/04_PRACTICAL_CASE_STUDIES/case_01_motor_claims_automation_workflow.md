# Practical Consulting Case 01: Motor Claims Digital FNOL to STP Workflow

## Business Scenario, Process Architecture (BPMN 2.0), Exception Routing, and Business Rules



---



## 1. Client Engagement Background



A premier UK personal lines motor insurer with 1.2 million active policyholders is experiencing severe claims processing bottlenecks. The current claims journey relies on call-center manual intake, leading to:

- Average First Notice of Loss (FNOL) call duration: 18 minutes.

- Average claims cycle time for minor non-injury claims: 14 business days.

- Claims handling administrative expense ratio: 12.8% (industry top-quartile: 7.5%).



LTIMindtree has been contracted as the primary System Integration partner to design and implement an omnichannel **Digital FNOL and Straight-Through Processing (STP) Engine** integrated with Guidewire ClaimCenter.



---



## 2. Business Process Architecture (BPMN 2.0 Workflow)



The TO-BE solution automates claims adjudication for low-complexity physical damage claims without requiring human claims adjuster intervention.



```

[Policyholder Mobile / Web Intake]

              |

              v

[Step 1: Automated Policy Validation API]

   |--> Fails (Policy Expired / Cancelled) ----------> [Decline & Exit]

   |--> Passes

              v

[Step 2: Real-Time Fraud & Anomaly Triage Engine]

   |--> Fraud Score >= 40 (Suspicious) -------------> [Route to Special Investigation Unit (SIU)]

   |--> Fraud Score < 40 (Clean)

              v

[Step 3: Complexity & Injury Gateway]

   |--> Bodily Injury Reported OR Third Party Disputed -> [Route to Senior Adjuster Work Queue]

   |--> Own Vehicle Damage Only AND Liability Clear

              v

[Step 4: Damage Severity & Repair Estimate Check]

   |--> Estimate > €2,000 ----------------------------> [Route to Field Desk Estimator]

   |--> Estimate <= €2,000 (Meets STP Threshold)

              v

[Step 5: Automated Straight-Through Processing (STP)]

   • Auto-create Claim & Sub-claim in Guidewire ClaimCenter

   • Set automated Indemnity Reserve (€1,500)

   • Deduct Policyholder Excess (€250)

   • Issue Digital Repair Voucher to In-Network Body Shop

   • Disburse Direct Payment to Repairer upon Completion

              v

[Claim Settled & Closed Automatically (Cycle Time: < 4 Hours)]

```



---



## 3. Detailed Business Rules Specification



| Rule ID | Rule Condition / Input | Decision Logic | Target System Action |

| :--- | :--- | :--- | :--- |

| **BR-STP-01** | `Date_of_Loss` vs `Policy_Effective_Date` | IF `Date_of_Loss` NOT BETWEEN `Inception_Date` AND `Expiry_Date` | Block FNOL. Set Status = 'Declined - Out of Scope'. Notify user via SMS. |

| **BR-STP-02** | Fraud Machine Learning Score | IF `ML_Fraud_Score` >= 40 OR `Days_Since_Inception` < 14 | Route claim file to SIU Queue. Suppress all automated payments. |

| **BR-STP-03** | Bodily Injury Indicator | IF `Injured_Count` > 0 OR `Emergency_Services_Attended` = TRUE | Mandatory referral to Specialist Bodily Injury Adjuster team. |

| **BR-STP-04** | Damage Cost Threshold | IF `AI_Computer_Vision_Estimate` <= €2,000.00 | Qualifies for STP Fast-Track repair authorization. |

| **BR-STP-05** | Deductible Calculation | Deduct `Voluntary_Excess` + `Compulsory_Excess` | Net Payout = Total Approved Repair Invoice minus Total Excess. |



---



## 4. Business Value Realization & Metrics



- **Cycle Time Reduction**: Minor claim turnaround drops from 14 days to under 4 hours.

- **Operating Cost Savings**: Direct claims handling cost per claim reduced from £145 to £18.

- **Customer Net Promoter Score (NPS)**: Projected to increase from +32 to +68.

