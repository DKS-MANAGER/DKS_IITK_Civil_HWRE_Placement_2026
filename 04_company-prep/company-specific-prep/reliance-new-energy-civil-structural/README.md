# Reliance New Energy — Civil & Structural Engineering (Transmission Projects) Placement Preparation Package

> **Company Profile:** Reliance New Energy Limited (RNEL) / Reliance Industries Limited (RIL)  
> **Target Designation:** Manager / Team Member – Civil `[PROFORMA]`  
> **Job Locations:** Navi Mumbai / Jamnagar `[PROFORMA]`  
> **Placement Proforma Category:** Oil & Gas / Energy `[PROFORMA]`  
> **Core Role:** Civil and structural engineering support for high-voltage transmission projects, including tower and foundation design up to 765 kV `[PROFORMA]` `[JD]`  
> **Compensation Package:** ₹15.00 LPA Total CTC (₹13.00 LPA Fixed + ₹2.00 LPA Variable) + ₹5.00 Lakh Deferred Retention Bonus (at 36 months) `[PROFORMA]`  
> **Target Candidate Profile:** Postgraduate Researcher, M.Tech Civil Engineering (Hydraulics & Water Resources Engineering), IIT Kanpur with B.Tech Civil Engineering, VNIT Nagpur `[VERIFIED]`

---

## 1. Executive Summary & Purpose

This repository is the dedicated, comprehensive placement preparation hub for the **Civil / Structural Engineer** profile at **Reliance New Energy**. 

Unlike generic civil construction or petrochemical piping roles, this profile is specialized in **Overhead Transmission Line Engineering** operating at extra-high-voltage (EHV) and ultra-high-voltage (UHV) levels up to **765 kV**. The appointed civil/structural engineer is responsible for structural analysis of steel lattice towers, sag-tension line clearance profiles, geotechnical ground interpretation, tower foundation engineering (pad-chimney, raft, pile), and statutory compliance with Indian Standards (IS) and Central Electricity Authority (CEA) safety guidelines.

```
                              RELIANCE NEW ENERGY
                          Transmission Civil Infrastructure
                                       │
        ┌──────────────────────────────┼──────────────────────────────┐
        │                              │                              │
        ▼                              ▼                              ▼
  Tower Engineering           Conductor & Clearance          Foundation Systems
  - Lattice Geometry          - Catenary / Sag-Tension       - Geotechnical Boreholes
  - IS 802 Member Sizing      - Wind Blowout / Swing         - Pad & Chimney (IS 4091)
  - PLS-TOWER / STAAD         - Ground & Crossings (CEA)     - Pile Groups in Coastal Clays
```

---

## 2. Source-of-Truth: Placement Proforma & JD Mapping

The following facts are recorded directly from the verified placement proforma `[PROFORMA]`:

| Parameter | Proforma Specification | Operational / Strategic Implications |
|---|---|---|
| **Company Name** | Reliance New Energy `[PROFORMA]` | Clean energy arm executing the 5,000-acre Jamnagar Giga Complex and grid interconnections. |
| **Designation** | Manager / Team Member – Civil `[PROFORMA]` | Dual title reflecting recruitment bands for postgraduate (M.Tech) engineering hires. |
| **Locations** | Navi Mumbai (Reliance Corporate Park) / Jamnagar (Giga Complex) `[PROFORMA]` | Engineering design headquarters in Navi Mumbai; site execution & testing at Jamnagar. |
| **Compensation** | CTC: ₹15.00 LPA (Base: ₹13.00 LPA, Variable: ₹2.00 LPA) `[PROFORMA]` | Excludes ₹5.00 Lakh retention bonus paid at 36 months with no clawback `[PROFORMA]`. |
| **Eligibility** | M.Tech in relevant domain; CGPA ≥ 8.0; No backlogs; 10th/12th/UG ≥ 60% `[PROFORMA]` | Blank program matrix in proforma requires placement office verification for HWRE `[UNVERIFIED]`. |
| **Selection Process** | Application → PPT → Technical Test → Technical Interview → HR Interview `[PROFORMA]` | High weightage on structural analysis, truss mechanics, geotechnical checks, and codes. |

### JD Responsibilities to Preparation Module Matrix

Every responsibility defined in the proforma job description `[JD]` is mapped to dedicated preparation modules:

| # | Stated Job Responsibility `[JD]` | Primary Preparation Modules | Key Software & Standards |
|---|---|---|---|
| 1 | Assist in tower type selection, member sizing, and optimization | `01_transmission-fundamentals/`, `03_loading-and-structural-design/` | IS 802 (Part 1/Sec 1), PLS-TOWER, STAAD.Pro |
| 2 | Sag-tension, wind/seismic loading, and conductor clearance checks | `02_sag-tension-and-clearance/`, `03_loading-and-structural-design/` | Catenary math, IS 5613, CEA Safety Regs 2010 |
| 3 | Structural modelling using PLS-CADD, PLS-TOWER, and STAAD.Pro | `04_software/`, `11_case-studies/tower-modelling.md` | PLS-CADD, PLS-TOWER, STAAD.Pro v8i/CONNECT |
| 4 | Support foundation design (pad, raft, pile) using geotechnical reports | `05_geotechnical-and-foundations/`, `11_case-studies/foundation-design.md` | IS 4091, IS 2911, IS 1904, Terzaghi/Meyerhof |
| 5 | Prepare BOQs, BBS, material take-offs; review vendor submissions | `07_boq-and-vendor-review/`, `06_rcc-steel-and-detailing/` | IS 1200, IS 2502, SP 34, Material reconciliation |
| 6 | Ensure compliance with IS 802/5613/456/800 and CEA guidelines | `08_codes-and-regulations/`, `STANDARDS_AND_CODES.md` | IS 802, IS 5613, IS 456:2000, IS 800:2007, CEA Regs |

---

## 3. Directory Architecture

This preparation package is structured into 13 modular subdirectories and 10 root governance documents:

```text
reliance-new-energy-civil-structural/
├── README.md                           # Master navigation and package overview (This File)
├── ROLE.md                             # Comprehensive role analysis and JD breakdown
├── PLACEMENT_FACTS.md                  # Proforma facts, eligibility, compensation, hiring timeline
├── COMPANY_RESEARCH.md                 # RNEL business research, Jamnagar Giga Complex, transmission grid
├── ELIGIBILITY_AND_COMPENSATION.md     # Deep dive into CTC structure, retention bonus, and department eligibility
├── STUDY_GUIDE.md                      # High-yield 7-day, 14-day, and 30-day study roadmaps
├── READINESS_SCORECARD.md              # Quantitative self-assessment scorecard across all 6 JD areas
├── STANDARDS_AND_CODES.md              # Comprehensive index of IS codes, CEA regulations, and design manuals
├── SOURCES_AND_VERIFICATION.md         # Bibliographic index with links, verification dates, and evidence labels
├── UPGRADE_CHANGELOG.md                # Detailed log of package creation, technical additions, and audits
│
├── 01_transmission-fundamentals/      # Transmission electrical-civil basics, tower types, conductor systems
├── 02_sag-tension-and-clearance/       # Catenary mechanics, thermal sag, wind swing, CEA clearance rules
├── 03_loading-and-structural-design/   # Dead/wind/broken-wire loading, truss mechanics, member sizing
├── 04_software/                        # PLS-CADD, PLS-TOWER, STAAD.Pro workflows and comparisons
├── 05_geotechnical-and-foundations/   # Borehole interpretation, pad-chimney, pile groups, stability checks
├── 06_rcc-steel-and-detailing/         # Limit state RCC, structural steel, chimney connections, detailing
├── 07_boq-and-vendor-review/           # Quantity take-offs, Bar Bending Schedules, vendor technical audit
├── 08_codes-and-regulations/           # Detailed clause-by-clause guides for IS 802, 5613, 456, 800, CEA
├── 09_assessments/                     # Technical question bank (100+ Qs) and 3 timed full-length mock tests
├── 10_interviews/                      # Technical, scenario-based, and HR interview guides
├── 11_case-studies/                    # 5 end-to-end practical design problems with numerical solutions
├── 12_candidate-fit/                   # Candidate profile fit, HWRE-to-transmission transfer, gap defense
└── 13_resources/                       # Curated textbooks, NPTEL courses, official manuals, video links
```

---

## 4. How to Use This Preparation Package

1. **Phase 1 — Ground Truth & Orientation (Day 1):** Read [ROLE.md](ROLE.md), [PLACEMENT_FACTS.md](PLACEMENT_FACTS.md), [ELIGIBILITY_AND_COMPENSATION.md](ELIGIBILITY_AND_COMPENSATION.md), and [COMPANY_RESEARCH.md](COMPANY_RESEARCH.md). Understand the corporate scope and transmission role.
2. **Phase 2 — Core Technical Theory (Days 2–5):** Complete the technical chapters in [01_transmission-fundamentals/](01_transmission-fundamentals/), [02_sag-tension-and-clearance/](02_sag-tension-and-clearance/), and [03_loading-and-structural-design/](03_loading-and-structural-design/). Master catenary equations and IS 802 loading combinations.
3. **Phase 3 — Foundations & Detailing (Days 6–9):** Study [05_geotechnical-and-foundations/](05_geotechnical-and-foundations/), [06_rcc-steel-and-detailing/](06_rcc-steel-and-detailing/), and [07_boq-and-vendor-review/](07_boq-and-vendor-review/). Solve the worked examples for pad-chimney foundation uplift and BBS calculations.
4. **Phase 4 — Software & Standards (Days 10–12):** Review [04_software/](04_software/) and [08_codes-and-regulations/](08_codes-and-regulations/). Learn the modeling workflow in PLS-CADD, PLS-TOWER, and STAAD.Pro.
5. **Phase 5 — Assessments & Case Studies (Days 13–17):** Take the 3 timed mock tests in [09_assessments/](09_assessments/) and review solutions in [11_case-studies/](11_case-studies/).
6. **Phase 6 — Interview Defense (Days 18–20):** Rehearse candidate fit in [12_candidate-fit/](12_candidate-fit/) and scenario questions in [10_interviews/](10_interviews/).

---

## 5. Candidate Privacy & Evidentiary Protection

- **Candidate Privacy Notice:** In strict compliance with institutional guidelines, all personal identifiers (name, roll number, phone number) are eliminated from this repository. The candidate is uniformly designated as **"The Candidate"** or **"M.Tech Civil (HWRE) postgraduate researcher"**.
- **Evidence Labeling System:** Every factual statement, design criterion, and recommendation is tagged with standard provenance labels:
  - `[PROFORMA]` — Verified IIT Kanpur placement proforma data.
  - `[JD]` — Explicit text from the job description responsibilities.
  - `[OFFICIAL]` — Verified corporate or regulatory publication (RIL Annual Report, CEA, CTU).
  - `[STANDARD]` — Mandatory clause or formula from published IS Codes / CEA regulations.
  - `[TEXTBOOK]` — Established civil/structural engineering literature.
  - `[INFERENCE]` — Logical engineering deductions based on project requirements.
  - `[PRACTICE]` — Synthetic educational exercises and recommended study drills.
  - `[UNVERIFIED]` — Ambiguities explicitly flagged for placement office or HR confirmation.
