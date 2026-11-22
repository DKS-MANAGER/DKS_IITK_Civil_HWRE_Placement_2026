# Underwriting & Claims Deep-Dive: Principles, Economics & Operations

## Legal Pillars, Actuarial Loss Ratios, FNOL Workflows & Fraud Analytics



---



## 1. The Five Fundamental Legal Principles of Insurance



Every software rule, business validation, and database schema in Guidewire or Duck Creek exists to uphold these legal pillars:



### 1. Principle of Insurable Interest

- **Definition**: The insured party must have a recognized legal or financial stake in the subject matter of insurance, such that they suffer a genuine financial loss if damage occurs.

- **IT Business Rule Example**: In a motor insurance policy portal, a user cannot purchase a comprehensive insurance policy on a neighbor's vehicle unless they are the registered keeper or co-owner. System must validate vehicle registration document (V5C in UK) against policyholder name.



### 2. Principle of Utmost Good Faith (*Uberrimae Fidei*)

- **Definition**: Both the insurer and the policyholder are obligated to disclose all material facts fully and honestly. Material facts are any circumstances that would influence a prudent underwriter's decision to accept the risk or calculate the premium.

- **IT Implementation**: Pre-populated declarations, third-party API data verification (e.g., driver license DVLA checks in UK to detect undisclosed driving convictions).



### 3. Principle of Indemnity

- **Definition**: Insurance is designed to restore the insured party to the exact financial position they enjoyed immediately prior to the loss-no more, no less. The insured cannot profit from an insurance claim.

- **IT Implementation**: Depreciation calculations, deductibles/excess application, betterment deductions in claims settlement algorithms.



### 4. Principle of Subrogation

- **Definition**: Upon indemnifying the policyholder, the insurer legally assumes all rights to pursue liable third parties to recover the paid claim amount.

- **Claims Workflow Example**: Driver A is rear-ended by Driver B. Driver A's insurer pays €5,000 to repair Driver A's car. Driver A's insurer then initiates subrogation against Driver B's insurer to recoup the €5,000 payout.



### 5. Principle of Proximate Cause (*Causa Proxima*)

- **Definition**: The active, efficient cause that sets in motion a train of events bringing about a loss, without the intervention of any force starting and working actively from a new and independent source.

- **Adjudication Rule**: If an exclusion applies to the proximate cause, the entire claim is declined even if subsequent events were covered perils.



---



## 2. Insurance Economics & Key Financial Ratios



Insurance companies generate revenue from underwriting profit and investment returns. A Business Analyst must know these formulas:



### 1. Incurred Losses

$$\text{Incurred Losses} = \text{Paid Losses} + \Delta \text{Loss Reserves} + \text{Loss Adjustment Expenses (LAE)}$$

- *Paid Losses*: Actual cash paid out to claimants during the financial period.

- *Loss Reserves*: Estimated funds set aside for open reported claims and IBNR (Incurred But Not Reported) claims.

- *LAE*: Legal, investigation, and engineering fees incurred during claims handling (divided into Allocated LAE and Unallocated LAE).



### 2. Earned Premium vs Written Premium

- **Gross Written Premium (GWP)**: Total premium on all policies issued during a financial year.

- **Net Earned Premium (NEP)**: The portion of written premium that corresponds to the expired risk exposure during the period. (e.g., A €1,200 annual policy issued on July 1 has earned €600 by December 31).



### 3. The Combined Ratio: The Ultimate Measure of Underwriting Profitability



$$\text{Loss Ratio} = \frac{\text{Incurred Losses}}{\text{Net Earned Premium}} \times 100$$



$$\text{Expense Ratio} = \frac{\text{Underwriting Expenses + Acquisition Costs}}{\text{Net Written Premium}} \times 100$$



$$\mathbf{\text{Combined Ratio}} = \mathbf{\text{Loss Ratio} + \text{Expense Ratio}}$$



- **Combined Ratio < 100%**: The insurer is making an **Underwriting Profit** (e.g., 94% combined ratio means €0.06 profit for every €1 premium earned).

- **Combined Ratio > 100%**: The insurer is suffering an **Underwriting Loss** (relying on investment returns to achieve solvency).



---



## 3. The Modern Claims Management Lifecycle



```

[Incident Occurs]

       |

       v

+----------------------------------------------------------------------------------------------------+

| STAGE 1: FIRST NOTICE OF LOSS (FNOL)                                                               |

| • Omnichannel digital capture (Mobile photo upload, web portal, telematics crash sensor)           |

| • Automatic policy validation (Coverage active? Peril covered? Deductible identified?)            |

+----------------------------------------------------------------------------------------------------+

       |

       v

+----------------------------------------------------------------------------------------------------+

| STAGE 2: TRIAGE, SEGMENTATION & ASSIGNMENT                                                         |

| • Fast-Track / STP: Minor damage, low fraud score, clear liability -> Auto-approved to repairer   |

| • Complex / Field: Bodily injury, multi-vehicle, liability dispute -> Assigned to Senior Adjuster  |

| • SIU Referral: High fraud score -> Special Investigation Unit                                     |

+----------------------------------------------------------------------------------------------------+

       |

       v

+----------------------------------------------------------------------------------------------------+

| STAGE 3: RESERVE ESTABLISHMENT                                                                     |

| • Initial Case Reserve posted to general ledger within 24 hours                                     |

| • System monitors reserve adequacy as medical/repair bills arrive                                  |

+----------------------------------------------------------------------------------------------------+

       |

       v

+----------------------------------------------------------------------------------------------------+

| STAGE 4: ADJUDICATION & LOSS ADJUSTMENT                                                            |

| • Repair estimate reviewed (AI computer vision photo estimation or engineer inspection)            |

| • Liability determination (100% fault, split liability 50/50, or non-fault)                        |

+----------------------------------------------------------------------------------------------------+

       |

       v

+----------------------------------------------------------------------------------------------------+

| STAGE 5: SETTLEMENT, RECOVERY & CLOSURE                                                            |

| • Policyholder deductible deducted from payout                                                     |

| • Electronic disbursement via SEPA / Faster Payments                                               |

| • Subrogation packet dispatched to at-fault third-party insurer                                    |

| • Salvage vehicle auctioned to recoup residual asset value                                         |

+----------------------------------------------------------------------------------------------------+

```



---



## 4. Claims Fraud Indicators ("Red Flags") for BA Rules



Insurance fraud accounts for an estimated €13+ billion in annual claims leakage across Europe. Automated fraud rule engines score claims during FNOL using these red flags:

1. **Timing Anomalies**: Claim filed within 7 days of policy inception or immediately prior to policy expiry.

2. **Recent Coverage Increases**: Policyholder substantially increased property or vehicle coverage limits shortly before the loss event.

3. **Inconsistent Documentation**: Digital image metadata (EXIF data) reveals loss photos were taken weeks before the reported date of loss, or taken in a different geographic coordinate.

4. **Repeat Parties**: Third-party medical clinic, towing service, or solicitor linked to multiple suspicious claims in the database.

