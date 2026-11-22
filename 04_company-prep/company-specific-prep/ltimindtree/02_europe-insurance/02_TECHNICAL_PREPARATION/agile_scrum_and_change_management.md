# Agile Scrum, Sprint Execution & Change Management

## Scrum Ceremonies, Backlog Grooming, Sprint Metrics, and Consulting Change Control



---



## 1. Agile Scrum in Large-Scale Insurance IT Projects



Global IT consulting engagements (such as LTIMindtree implementing Guidewire for a European carrier) follow the **Scaled Agile Framework (SAFe)** or standard **Scrum**. 



### The Core Scrum Team:

- **Product Owner (PO)**: Client representative owning the product vision, prioritizing business backlog items, and accepting completed user stories.

- **Business Analyst (BA)**: The operational bridge who breaks epics into technical user stories, details acceptance criteria, clarifies business rules during sprints, and supports testing.

- **Scrum Master (SM)**: Facilitates ceremonies, removes technical/organizational blockers, and protects the team's velocity.

- **Development & QA Team**: Cross-functional team of Gosu developers, UI/UX engineers, integration specialists, and QA automation engineers.



---



## 2. Key Scrum Ceremonies & The BA's Active Role



```

+----------------------------------------------------------------------------------------------------+

|                                    2-WEEK SPRINT CYCLE CEREMONIES                                  |

+-------------------+-------------------+--------------------+-------------------+-------------------+

| SPRINT PLANNING   | DAILY STANDUP     | BACKLOG REFINEMENT | SPRINT REVIEW     | RETROSPECTIVE     |

| (Day 1 - 2 Hours) | (Daily - 15 Mins) | (Mid-Sprint - 1 Hr)| (Last Day - 1 Hr) | (Last Day - 45 M) |

+-------------------+-------------------+--------------------+-------------------+-------------------+

| • Select stories  | • What did I do?  | • Decompose epics  | • Demo working    | • What went well? |

| • Confirm capacity| • What will I do? | • Clarify rules    |   software to     | • What went wrong?|

| • Agree on Sprint | • Any blockers?   | • Re-estimate with |   client business | • Action items for|

|   Goal.           | (BA clarifies     |   Planning Poker.  |   sponsors.       |   continuous      |

|                   |  business rules). |                    |                   |   improvement.    |

+-------------------+-------------------+--------------------+-------------------+-------------------+

```



---



## 3. Definition of Ready (DoR) vs Definition of Done (DoD)



To prevent ambiguous scope and ensure quality delivery, teams enforce strict entry and exit criteria:



### Definition of Ready (DoR) - Entry Criteria to Sprint:

1. User story is written in standard role-action-benefit syntax.

2. Acceptance criteria are fully articulated in Gherkin syntax.

3. UI/UX Figma wireframes are attached (if applicable).

4. External API dependencies and data mapping fields are identified.

5. Story has been sized (Story Points assigned) by the delivery team.



### Definition of Done (DoD) - Exit Criteria for Release:

1. Code written, peer-reviewed, and merged into the main branch.

2. 100% unit tests pass with minimum 80% code coverage.

3. System Integration Testing (SIT) executed and passed in the staging environment.

4. Zero open Severity 1/2 defects.

5. User story accepted and signed off by the Product Owner.



---



## 4. Change Management & Scope Creep Control



In fixed-price or milestone-based IT consulting contracts, **Scope Creep** (the uncontrolled expansion of project scope without adjustments to time, cost, and resources) is the single greatest threat to profitability.



### The Formal Change Request (CR) Process:

1. **Identification**: Stakeholder requests a modification not covered in the approved BRD (e.g., "We now also want to support telematics crash sensor ingestion in Phase 1").

2. **Impact Assessment**: BA and Technical Architect evaluate the triple constraints:

   - *Scope*: Additional interfaces and rule engines required.

   - *Time*: Estimated 4 weeks additional sprint effort.

   - *Cost*: €60,000 additional professional service fees.

3. **CR Documentation**: Authoring a formal Change Request Document detailing business rationale, cost, schedule impact, and risks.

4. **Steering Committee Approval**: Formal sign-off by client sponsor and LTIMindtree delivery director before code development commences.

