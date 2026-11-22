# Reinsurance, Risk Transfer & Capital Adequacy

## Treaty vs Facultative Reinsurance, Proportional vs Non-Proportional Structures, and CAT Bonds



---



## 1. What is Reinsurance?



**Reinsurance** is "insurance for insurance companies." In a reinsurance contract, the primary insurer (known as the **Ceding Company** or **Cedant**) transfers a portion of its portfolio risk to a specialized secondary risk carrier (the **Reinsurer**, such as Munich Re, Swiss Re, or Hannover Re).



### Core Strategic Motivations for Insurers:

1. **Capacity Expansion**: Allows a primary insurer to underwrite large commercial risks (e.g., a €500M industrial refinery) that exceed its individual financial capacity.

2. **Catastrophe Protection**: Prevents balance sheet insolvency from localized natural disasters (e.g., European Windstorm Ciarán or Rhine River basin flooding) affecting thousands of policyholders simultaneously.

3. **Solvency Capital Relief**: Under European **Solvency II**, transferring peak underwriting risk reduces the insurer's **Solvency Capital Requirement (SCR)**, freeing up regulatory capital for investment.

4. **Earnings Stabilization**: Dampens year-on-year volatility in underwriting results.



---



## 2. Reinsurance Contract Classifications



```

                                      +------------------------------------+

                                      |       REINSURANCE CONTRACTS        |

                                      +-----------------+------------------+

                                                        |

                    +-----------------------------------+-----------------------------------+

                    |                                                                       |

+-------------------+--------------------+                             +--------------------+-------------------+

|         TREATY REINSURANCE             |                             |       FACULTATIVE REINSURANCE         |

|  - Automatic coverage for an entire    |                             |  - Negotiated on an individual,       |

|    portfolio/class of policies.        |                             |    case-by-case basis.                |

|  - Reinsurer obligated to accept all   |                             |  - Reinsurer has freedom to accept    |

|    risks meeting treaty definition.    |                             |    or reject each risk submitted.     |

+-------------------+--------------------+                             +--------------------+-------------------+

                    |                                                                       |

        +-----------+-----------+                                               +-----------+-----------+

        |                       |                                               |                       |

+-------+--------+      +-------+--------+                              +-------+--------+      +-------+--------+

|  PROPORTIONAL  |      | NON-PROPORTION.|                              |  PROPORTIONAL  |      | NON-PROPORTION.|

| (Quota Share / |      | (Excess of Loss|                              | (Fac Quota     |      | (Fac Excess    |

|  Surplus)      |      |  / Stop Loss)  |                              |  Share)        |      |  of Loss)      |

+----------------+      +----------------+                              +----------------+      +----------------+

```



---



## 3. Mathematical Mechanics of Reinsurance Structures



### Structure 1: Quota Share (Proportional Treaty)

- **Mechanism**: The insurer and reinsurer agree on a fixed percentage split (e.g., 70% Cedant / 30% Reinsurer).

- **Premiums & Losses**: The reinsurer receives 30% of all gross premiums (minus a **Ceding Commission** paid to the insurer to cover operating costs) and pays 30% of all incurred losses.

- *Example*:

  - Policy Premium: €1,000. Loss occurs: €20,000.

  - Reinsurer pays: $0.30 \times 20,000 = €6,000$. Cedant pays: €14,000.



### Structure 2: Surplus Treaty (Proportional)

- **Mechanism**: The insurer sets a monetary retention limit called a **"Line"** (e.g., €100,000). The reinsurer accepts coverage up to a specified multiple of lines (e.g., 5 Lines = €500,000 capacity).

- *Scenario A*: Building insured for €100,000 (1 Line). Insurer retains 100% of risk and premium.

- *Scenario B*: Commercial plant insured for €400,000 (4 Lines). Insurer retains 1 Line (25%), Reinsurer assumes 3 Lines (75%). Losses are split 25% / 75%.



### Structure 3: Excess of Loss (XOL / Non-Proportional)

- **Mechanism**: The reinsurer only pays when an individual loss, catastrophe event, or cumulative portfolio loss exceeds an agreed retention threshold (the **Attachment Point**).

- **Notation**: Expressed as *"$X$ in excess of $Y$"* (or €X xs €Y).

- *Example*: €40M xs €10M Catastrophe Excess of Loss Treaty.

  - Insurer pays all losses up to €10M (Attachment Point).

  - Reinsurer pays all losses between €10M and €50M (Limit: €40M).

  - If a European river flood causes €35M in insured claims:

    - Primary Insurer pays: €10M.

    - XOL Reinsurer pays: €25M.



```

Total Loss: €35,000,000

+-------------------------------------------------------+

|  Reinsurer Share: €25,000,000                         |  <-- Falls within €40M xs €10M layer

+-------------------------------------------------------+

|  Insurer Retention (Attachment Point): €10,000,000    |  <-- Paid fully by Primary Insurer

+-------------------------------------------------------+

```



---



## 4. Alternative Risk Transfer (ART) & Catastrophe (CAT) Bonds



When traditional reinsurance market capacity is constrained following massive global disasters, insurers turn to the capital markets via **Insurance-Linked Securities (ILS)**:



### Catastrophe (CAT) Bonds:

1. **Structure**: An insurer sets up an offshore Special Purpose Vehicle (SPV). The SPV issues bonds to institutional investors (pension funds, hedge funds) and holds the principal in escrow.

2. **Normal Scenario**: If no catastrophe occurs during the 3-year bond tenure, investors receive high periodic coupon payments (funded by insurer premiums), and their full principal is returned at maturity.

3. **Catastrophe Trigger Event**: If a predefined catastrophe occurs (e.g., European storm with windspeeds exceeding 150 km/h or flood damage exceeding €1B industry index), the bond principal is **forfeited** and transferred directly to the insurer to pay policyholder claims.

