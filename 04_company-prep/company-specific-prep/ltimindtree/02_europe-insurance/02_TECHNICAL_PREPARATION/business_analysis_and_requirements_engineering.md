# Business Analysis & Requirements Engineering in Insurance IT Consulting

## Roles, Artifacts (BRD vs FRD), Process Mapping (BPMN 2.0), and Agile User Stories



---



## 1. The Role of the IT Business Analyst (BA) in Insurance Consulting



In an LTIMindtree consulting engagement, the **IT Business Analyst** operates as the strategic interface between European business stakeholders (Underwriting Heads, Claims Operations, Actuaries, Compliance Officers) and Technical Delivery Teams (System Architects, Guidewire Developers, Integration Engineers, QA Testers).



### Core BA Competencies:

1. **Requirements Elicitation**: Running structured discovery workshops, conducting user interviews, reviewing legacy system documentation, and shadowing claims handlers.

2. **Gap Analysis**: Evaluating the variance between the client's current operational state (AS-IS) and out-of-the-box (OOTB) capabilities of target core platforms (e.g., Guidewire Base Product vs Client Customization).

3. **Artifact Production**: Authoring clear, unambiguous, and testable specifications.

4. **Traceability**: Ensuring every business objective maps to functional requirements, agile user stories, test cases, and code deployments (Requirements Traceability Matrix - RTM).



---



## 2. Artifact Comparison: BRD vs FRD vs FSD



| Specification Dimension | Business Requirements Document (BRD) | Functional Requirements Document (FRD) | Functional Specification Document (FSD) / Tech Spec |

| :--- | :--- | :--- | :--- |

| **Primary Audience** | Business Sponsors, CUO, Head of Claims, Programme Director. | IT Project Managers, Lead Business Analysts, Solution Architects, QA Leads. | Software Developers, Guidewire Gosu Developers, Integration Architects. |

| **Core Question Answered** | **"WHAT"** business problem must be solved and **"WHY"** (strategic business outcome). | **"WHAT"** the system must do to fulfill the business requirement (behavioral rules). | **"HOW"** the system will be built technically (APIs, schemas, data types, UI components). |

| **Typical Level of Detail** | High-level business process flows, business goals, regulatory constraints, ROI expectations. | Detailed screen wireframes, field validations, business calculation rules, error handling flows. | Entity-relationship diagrams, Guidewire data model extensions (`.eti` files), REST API payloads. |

| **Sign-Off Authority** | Client Business Product Owner / Steering Committee. | Client Domain Lead & System Integration Architect. | Technical Delivery Lead & Engineering Manager. |



---



## 3. Business Process Model and Notation (BPMN 2.0)



BPMN 2.0 is the global enterprise standard for mapping business workflows. BAs use BPMN diagrams to establish baseline AS-IS processes and architect streamlined TO-BE digital states.



### Core BPMN 2.0 Elements:

- **Pools & Swimlanes**: Represent organizational entities and internal roles (e.g., Pool: "Motor Claims Process", Lanes: "Policyholder", "Claims Adjuster", "Core ClaimCenter Engine", "Repair Garage").

- **Events**:

  - *Start Event* (Thin green circle): Initiation of process (e.g., "FNOL Received").

  - *Intermediate Event* (Double circle): Delays, timers, or message catches (e.g., "Wait for Police Report - 5 Days").

  - *End Event* (Thick red circle): Termination of flow (e.g., "Claim Settled & Closed").

- **Activities / Tasks** (Rounded rectangle): Specific work performed (e.g., "Validate Policy Inception Date").

- **Gateways** (Diamond shape): Controlling branching and merging of sequence flows:

  - *Exclusive Gateway (XOR - 'X')*: Only one outgoing path is taken based on a condition (e.g., "Is Claim Amount < €1,500? Yes / No").

  - *Parallel Gateway (AND - '+')*: Concurrent paths executed simultaneously (e.g., "Simultaneously Notify Repair Shop AND Reserve Funds").

  - *Inclusive Gateway (OR - 'O')*: One or more paths taken based on multiple conditions.



---



## 4. Writing Agile User Stories: INVEST & Gherkin Syntax



Modern insurance implementations utilize Agile Scrum frameworks. BAs decompose high-level business epics into executable User Stories.



### The INVEST Quality Framework:

- **I**ndependent: Can be developed and released without depending on other stories.

- **N**egotiable: Open to discussion between product owner and developers.

- **V**aluable: Delivers tangible business value to the end user or client.

- **E**stimable: Development effort can be accurately sized by the sprint team.

- **S**mall: Fits cleanly within a single two-week sprint cycle.

- **T**estable: Possesses verifiable criteria for automated or manual QA pass/fail.



### Industry-Standard User Story Example:



**Story ID**: `US-GW-PC-1042`  

**Title**: Automated Flood Hazard Surcharge for Commercial Property Underwriting  

**Role**: As a Commercial Lines Underwriter  

**Action**: I want the PolicyCenter rating engine to automatically query environmental flood risk APIs and apply a risk surcharge to properties within high-hazard zones  

**Benefit**: So that we price extreme weather catastrophe exposure accurately without manual referral delays.



#### Acceptance Criteria in Gherkin Syntax (Given-When-Then):



```gherkin

Feature: Commercial Property Flood Risk Surcharge



  Scenario: Property located within Zone A (100-year floodplain)

    Given a commercial building quote application is in progress

    And the property geographical coordinates fall within Environment Agency Flood Zone A

    And the building has not installed flood mitigation barriers

    When the rating engine executes the premium calculation

    Then the system must apply a mandatory 25% surcharge to the base property damage premium

    And the system must apply a minimum flood excess (deductible) of €5,000

    And the quote summary screen must display the alert: "Zone A High Flood Hazard Surcharge Applied"



  Scenario: Property with certified flood mitigation barriers in Zone A

    Given a commercial building quote application is in progress

    And the property geographical coordinates fall within Environment Agency Flood Zone A

    And the applicant provides a valid certified flood defense certificate

    When the rating engine executes the premium calculation

    Then the system must apply a reduced surcharge of 10% to the base property damage premium

    And the referral rule "UW-FLOOD-REVIEW" must be triggered for underwriter sign-off

```

