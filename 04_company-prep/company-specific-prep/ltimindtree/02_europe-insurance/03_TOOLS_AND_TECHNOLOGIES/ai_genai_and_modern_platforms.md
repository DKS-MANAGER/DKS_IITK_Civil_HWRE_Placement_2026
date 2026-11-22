# AI, Generative AI & Modern Core Platforms (Guidewire & Duck Creek)

## Architecture of Guidewire Suite, Duck Creek, AI Underwriting Triage, and LLM Claims Summarization



---



## 1. Core Insurance Platforms: Guidewire & Duck Creek



LTIMindtree is a global system integration leader for **Guidewire Software** and **Duck Creek Technologies**. Understanding these platforms is a major differentiator in technical interviews.



### The Guidewire InsuranceSuite Architecture:

Guidewire provides three core transaction processing engines built on Java/Gosu and deployed on the **Guidewire Cloud Platform (GWCP)** on AWS:



```

+----------------------------------------------------------------------------------------------------+

|                                    GUIDEWIRE CLOUD PLATFORM (GWCP)                                 |

+----------------------------------------------------------------------------------------------------+

|                                                                                                    |

|  +-------------------------+   +-------------------------+   +-------------------------+          |

|  |       POLICYCENTER      |   |       CLAIMCENTER       |   |      BILLINGCENTER      |          |

|  +-------------------------+   +-------------------------+   +-------------------------+          |

|  | • Product Designer      |   | • Digital FNOL Intake   |   | • Invoicing & Schedules |          |

|  | • Rating Engine         |   | • Segment & Auto-Assign |   | • Payment Processing    |          |

|  | • Underwriting Rules    |   | • Financial Reserves    |   | • Broker Commissions    |          |

|  | • Mid-Term Adjustments  |   | • Litigation & Adjusters|   | • Dunning Procedures    |          |

|  | • Policy Renewal/Cancel |   | • Subrogation & Salvage |   | • Premium Allocation    |          |

|  +-------------------------+   +-------------------------+   +-------------------------+          |

|               ^                             ^                             ^                        |

|               |                             |                             |                        |

|  +------------+-----------------------------+-----------------------------+------------+          |

|  |                     GUIDEWIRE INTEGRATION GATEWAY & ENTERPRISE BUS                  |          |

|  |             (Cloud Integration Framework, REST APIs, Apache Kafka, CDA Data Streams)|          |

+--+-------------------------------------------------------------------------------------+----------+

```



### Guidewire vs Duck Creek Technologies:

- **Guidewire**: Undisputed market leader for large, tier-1 global carriers (AXA, Zurich, Aviva). Highly robust, heavy architecture, written in Gosu/Java.

- **Duck Creek**: Strongest in mid-market and rapid product launches. Built on Microsoft Azure/.NET technology stack, featuring low-code/no-code configuration via Duck Creek Author.



---



## 2. Artificial Intelligence & Machine Learning in Insurance



AI is transforming insurance from a historical "detect and repair" model into a real-time "predict and prevent" model.



### Key Traditional AI/ML Use Cases:

1. **Underwriting Risk Scoring**: Gradient boosting models (XGBoost, LightGBM) score incoming risk submissions using hundreds of third-party variables (credit, driving telemetry, geographical elevation).

2. **Computer Vision Damage Assessment**: Policyholders upload smartphone photos of dented car bumpers; convolutional neural networks (CNNs) classify vehicle parts, estimate labor repair hours, and generate automated repair estimates within seconds.

3. **Fraud Detection & Anomaly Networks**: Graph neural networks (GNNs) map hidden relationships between policyholders, vehicle repair garages, doctors, and tow-truck operators to uncover organized "crash for cash" crime syndicates.



---



## 3. Generative AI (LLMs) in Insurance: Production Applications



European carriers partner with LTIMindtree to deploy secure, private Large Language Models (LLMs) compliant with EU AI Act and GDPR regulations.



### Key Generative AI Implementations:

1. **Unstructured Document Ingestion (Document AI)**:

   - *Problem*: Commercial claims files contain hundreds of pages of unstructured PDF police statements, medical records, and engineering structural reports.

   - *GenAI Solution*: RAG (Retrieval-Augmented Generation) pipelines parse, vectorize, and summarize complex claims files, providing adjusters with concise 1-page chronological timelines and liability summaries.

2. **Underwriter Submission Summarizer**:

   - Parses 50-page commercial broker slips, extracting property asset schedules, historical loss runs, and hazardous materials declarations into standardized Guidewire PolicyCenter input fields.

3. **Conversational Policyholder Assistance**:

   - Customer-facing agents powered by LLMs that answer complex coverage questions ("Is my basement covered against stormwater backup?") by citing specific policy clauses directly from the policy wording.

