# Practical Consulting Case 07: GenAI Claims Summarization Engine BRD

## Comprehensive Business Requirements Document for LLM-Powered Commercial Property File Summarizer



---



## 1. Document Control & Sign-Off Metadata



- **Project Name**: Project Hyperion - GenAI Commercial Claims Assistant

- **Client**: Continental European Property & Casualty Insurer

- **Consulting Lead**: LTIMindtree Europe Insurance Business Unit

- **Author**: Domain Trainee / Lead IT Business Analyst

- **Version**: 1.0 (Final Draft for Steering Committee Sign-Off)



---



## 2. Business Problem & Executive Justification



Commercial property insurance claims files routinely exceed 200 pages of unstructured documentation:

- First Notice of Loss narratives, loss adjuster engineering reports, municipal fire/police incident reports, contractor itemized repair bids, and legal correspondence.

- Senior Claims Adjusters spend an average of **3.5 hours per claim file** simply reading, cross-referencing, and synthesizing facts before establishing financial reserves.

- **Strategic Goal**: Implement a secure, enterprise Generative AI solution using Retrieval-Augmented Generation (RAG) integrated with Guidewire ClaimCenter to ingest PDF files and generate structured 1-page summaries within 30 seconds.



---



## 3. Scope of the System



```

[Unstructured Claim PDFs] 

           |

           v

[Secure Ingestion & Optical Character Recognition (OCR) Pipeline]

           |

           v

[Text Chunking & Embedding Generation (Domain-Tuned Embeddings)]

           |

           v

[Vector Database (Pinecone / Azure AI Search)]

           |

           v

[RAG Query Engine + Anthropic Claude / GPT-4o on Azure Sovereign Cloud]

           |

           v

[Structured Output Ingested into Guidewire ClaimCenter Claim Notes]

  • Chronological Loss Timeline

  • Coverage Clause Mapping & Verification

  • Subrogation Potential Flag (Yes/No with Rationale)

  • Recommended Reserve Bracket (€)

```



---



## 4. Functional Requirements Matrix



| Req ID | Functional Requirement Description | Priority | Target User |

| :--- | :--- | :--- | :--- |

| **FR-GENAI-01** | System shall ingest multi-format attachments (PDF, TIFF, DOCX, JPEG) up to 100 MB per file. | Must Have (M) | Claims Adjuster |

| **FR-GENAI-02** | System shall extract and normalize incident timestamps into a unified chronological event sequence. | Must Have (M) | Claims Adjuster |

| **FR-GENAI-03** | System shall cross-reference claimed damage items against the active PolicyCenter policy coverage terms. | Must Have (M) | Technical Adjuster |

| **FR-GENAI-04** | System shall generate a Subrogation Opportunity Score with cited documentary evidence. | Should Have (S) | Recovery Specialist |

| **FR-GENAI-05** | System shall provide clickable source citations referencing exact PDF page numbers for every generated assertion (Zero Hallucination Tolerance). | Must Have (M) | Compliance / Legal |



---



## 5. Non-Functional & Regulatory Constraints (EU AI Act & GDPR)



- **Latency**: End-to-end summarization generation must complete within 45 seconds for a 150-page claim file.

- **GDPR Compliance**: All Personally Identifiable Information (PII) including policyholder names, IBANs, and health details must be dynamically masked prior to model inference.

- **Explainability**: The system must operate under human-in-the-loop (HITL) architecture; no claims rejection can be executed autonomously by the AI engine.

