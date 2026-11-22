# Comprehensive Code Reference Matrix: Standards, Clauses & Design Criteria

> **Scope:** Traceable mapping of Indian Standards (BIS), Central Electricity Authority (CEA) regulations, and international standards governing EHV/UHV transmission line engineering `[STANDARD]` `[OFFICIAL]`.

---

## 1. Master Code-Reference Matrix

| Standard Code & Edition | Full Official Title | Relevant Clause / Section | Engineering Subject Covered | Practical Design Application |
|---|---|---|---|---|
| [**IS 802 (Part 1 / Sec 1): 1995**](08_codes-and-regulations/is-802.md) | Use of Structural Steel in Overhead Transmission Line Towers - Loading | Clauses 8, 9, 10; Tables 1, 2, 3, 4 | Wind speed, terrain factors, gust factors ($G_T, G_C$), load combinations. | Computation of transverse wind on conductors, groundwires, and lattice body panels. |
| [**IS 802 (Part 1 / Sec 2): 1992**](08_codes-and-regulations/is-802.md) | Use of Structural Steel in Overhead Transmission Line Towers - Permissible Stresses | Clauses 6, 7; Tables 1, 5 | Parabolic and Euler compression buckling curves; slenderness modification. | Sizing of angle leg members and web bracings with bolted connection penalties. |
| [**IS 5613 (Part 1 to 3)**](08_codes-and-regulations/is-5613.md) | Code of Practice for Design of Overhead Power Lines | Clauses 4, 8; Table 1 | Conductor factors of safety; electrical clearances; conductor spacing. | Conductor sag-tension limits ($\le 35\%$ UTS everyday); electrical air gaps. |
| [**IS 4091: 1979**](08_codes-and-regulations/is-4091.md) | Code of Practice for Design and Construction of Foundations for Transmission Line Towers | Clauses 4, 5, 6, 7, 8, 9 | Truncated pyramid soil uplift model; foundation stability; stub setting. | Pad & Chimney footing sizing against net leg uplift pullout ($T_{\max}$). |
| [**IS 456: 2000**](08_codes-and-regulations/is-456.md) | Plain and Reinforced Concrete - Code of Practice (Fourth Revision) | Clauses 8, 26, 31, 34; Tables 3, 19 | Concrete durability; development length; one-way and two-way punching shear. | Structural design of chimney stem, base pad thickness, and rebar detailing. |
| [**IS 800: 2007**](08_codes-and-regulations/is-800.md) | General Construction in Steel - Code of Practice (Third Revision) | Clauses 6.4, 10; Tables 5, 10 | Net section tensile rupture; block shear; high-tensile bolted connections. | Tension member capacity checks and gusset connection detailing. |
| [**IS 2911 (Part 1 / Sec 2): 2010**](05_geotechnical-and-foundations/numerical-problems.md) | Design and Construction of Pile Foundations - Concrete Piles (Bored Cast-in-Situ) | Full Standard; Appendix C | Axial compression, skin friction uplift, lateral deflection ($T$-method). | Deep foundation design for river crossings, marshes, and soft soils. |
| [**CEA Safety Regulations, 2010 / 2023**](08_codes-and-regulations/cea-guidelines.md) | Central Electricity Authority (Measures Relating to Safety and Electric Supply) | Regulations 58, 60, 61, 64, 65 | Statutory ground clearances; clearances from buildings and crossings. | Mandatory baseline for PLS-CADD clearance auditing ($8.84\text{ m}$ for $400\text{ kV}$). |
| **IEEE Std 738-2012** | Standard for Calculating Current-Temperature Relationship of Bare Overhead Conductors | Sections 3, 4, 5 | Steady-state thermal equilibrium ($q_c + q_r = q_s + I^2 R$). | Thermal rating and ampacity determination for EHV conductors. |

---

## 2. Revision Summary
- All design calculations must explicitly cite governing BIS or CEA clauses.
- Mandatory statutory ground clearances per CEA Regulation 58 cannot be waived under any design condition.
- Foundations are designed against ultimate limit state combinations using IS 4091 and IS 456.
