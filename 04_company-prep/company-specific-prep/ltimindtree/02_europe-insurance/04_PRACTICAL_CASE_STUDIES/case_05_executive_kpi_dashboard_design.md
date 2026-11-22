# Practical Consulting Case 05: Executive Insurance KPI Dashboard Design

## Architecture and UI Wireframes for Chief Underwriting Officer (CUO) & Chief Operating Officer (COO)



---



## 1. Stakeholder Objectives



The executive leadership of a UK/European composite insurer requires a centralized Power BI dashboard refreshing daily from the cloud enterprise data warehouse. 

- **Chief Underwriting Officer (CUO)**: Needs real-time visibility into portfolio Loss Ratios, Rate Adequacy, GWP vs Budget, and Catastrophe Accumulation.

- **Chief Operating Officer (COO)**: Needs visibility into Claims Turnaround Time (TAT), Digital STP Rate, Claims Leakage, and Customer Retention.



---



## 2. Dashboard Information Architecture & Layout Wireframe



```

+----------------------------------------------------------------------------------------------------+

|  EXECUTIVE INSURANCE OPERATIONS & UNDERWRITING COMMAND CENTER | AS OF: 2026-11-19                  |

+----------------------------------------------------------------------------------------------------+

|  KPI BANNER 1: FINANCIAL HEALTH                                                                    |

|  [ Gross Written Premium ]    [ Net Earned Premium ]    [ Incurred Loss Ratio ] [ Combined Ratio ] |

|  € 142.5 M (+8.2% YoY)        € 118.2 M                 64.2% (Target: <65%)    94.8% (PROFITABLE) |

+----------------------------------------------------------------------------------------------------+

|  KPI BANNER 2: OPERATIONAL EFFICIENCY                                                              |

|  [ Claims STP Rate ]          [ Average Claims TAT ]    [ Open Case Reserves ]  [ Renewal Retention|

|  42.5% (Target: >40%)         8.4 Days (-3.2 Days)      € 48.7 M                88.4%              |

+----------------------------------------------------+-----------------------------------------------+

|  CHART 1: LOSS RATIO BY LINE OF BUSINESS           |  CHART 2: CLAIMS AGING BUCKETS & BOTTLENECK   |

|  • Commercial Property: 78.4% (Cat Flood Impact)  |  • 0 - 30 Days:  62% (Fast Track / STP)       |

|  • Personal Auto:       58.1%                     |  • 31 - 60 Days: 22%                          |

|  • General Liability:   61.5%                     |  • 61 - 90 Days: 11%                          |

|  • Marine & Cargo:      49.8%                     |  • 90+ Days:     5%  (Complex Bodily Injury)  |

+----------------------------------------------------+-----------------------------------------------+

|  GEOGRAPHICAL EXPOSURE HEATMAP (CAT ACCUMULATION)  |  TOP ACTIONABLE UNDERWRITING ALERTS           |

|  [ Interactive Leaflet Map: Rhine & Thames Basins ]|  1. Flood Risk Surcharge Alert: Rhine Basin   |

|  Shows aggregate Total Insured Value (TIV) by      |  2. Motor bodily injury litigation spike      |

|  postcode against 100-year flood hazard maps.      |  3. Solvency II Pillar 1 SCR Ratio: 182% OK   |

+----------------------------------------------------+-----------------------------------------------+

```

