# Practical Consulting Case 02: Commercial Property Underwriting Rule Engine

## Business Rules for Storm/Flood Catastrophe Risk, Spatial Geocoding, and Dynamic Pricing



---



## 1. Project Background



A leading pan-European commercial insurer is restructuring its commercial property underwriting book following historic flood losses along the Rhine and Meuse river basins. Under Solvency II capital standards, the insurer must prevent accumulation risk and price extreme meteorological events with precision.



LTIMindtree is designing the **Underwriting Business Rule Engine** embedded in Guidewire PolicyCenter to automate flood and windstorm risk assessment.



---



## 2. Technical Architecture & Spatial Integration



```

[Broker Commercial Submission]

              |

              v

[Guidewire PolicyCenter UI]

              |

              v (REST API Call)

[Spatial Risk Geocoding Microservice]

  • Latitude / Longitude Lookup

  • Distance to nearest River / Watercourse (m)

  • Ground Elevation above sea level (m)

  • 100-Year Flood Return Period (Q100 Inundation Depth)

              |

              v

[Guidewire PolicyCenter Rating & Underwriting Engine]

              |

    +---------+---------+

    |                   |

    v                   v

[Standard Rules]    [CAT Flood Rules]

    |                   |

    +---------+---------+

              |

              v

[Automated Decision: Accept / Surcharge / Refer / Decline]

```



---



## 3. Underwriting Decision Table: Flood & Windstorm



| Rule Code | Risk Parameters | Threshold Condition | Underwriting Action | Surcharge / Deductible Applied |

| :--- | :--- | :--- | :--- | :--- |

| **UW-FL-01** | Q100 Flood Inundation Depth | Inundation Depth = 0.0 m (Zone Low) | Auto-Accept | Standard base rate. Standard €1,000 excess. |

| **UW-FL-02** | Q100 Flood Inundation Depth | Inundation Depth between 0.1 m and 0.5 m | Auto-Accept with Surcharge | +25% Flood Base Rate. Minimum €5,000 flood excess. |

| **UW-FL-03** | Q100 Flood Inundation Depth | Inundation Depth between 0.51 m and 1.5 m | Mandatory Referral | Referred to Senior CAT Underwriter. Minimum €15,000 excess. |

| **UW-FL-04** | Q100 Flood Inundation Depth | Inundation Depth > 1.5 m | Auto-Decline | Rejection notice: "Flood risk exceeds treaty capacity limits." |

| **UW-WS-05** | Age of Roof & Construction | Roof Age > 25 Years AND Non-Standard | Surcharge | +15% Windstorm Rate. Roof endorsement exclusion added. |



---



## 4. Alignment with Candidate's M.Tech Civil / HWRE Background



This case study is an ideal talking point during technical interviews:

- The candidate can speak knowledgeably about how **1D/2D hydrodynamic flood models** (e.g., HEC-RAS, Saint-Venant equations) generate depth-velocity inundation maps that directly power the rating engine's decision tables.

