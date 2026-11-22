# Construction Execution, Site Engineering & Quality Assurance/Quality Control (QA/QC)

> **Scope:** Comprehensive construction execution protocol, stub setting mechanics, tower erection methodologies, tension stringing and sagging, Inspection and Test Plans (ITP), material quality compliance testing, site safety work permits, and practical troubleshooting for EHV/UHV transmission lines per IS 5613, IS 4091, IS 802, and CEA Safety Regulations `[STANDARD]` `[OFFICIAL]`.

---

## 1. Learning Objectives
- Formulate the chronological execution pipeline for transmission line civil and structural construction.
- Master the mechanical geometry, tolerances, and survey verification of stub setting templates.
- Compare tower erection methodologies (ground assembly vs. derrick/gin pole vs. mobile crane) and plumbness survey checks ($\le 1:360$).
- Detail tension stringing, dynamometer sag verification, and Stockbridge vibration damper placement.
- Structure formal Inspection and Test Plans (ITP) defining Hold, Witness, and Review checkpoints.
- Specify material testing protocols for concrete cube crushing, structural steel mill certificates, and zinc galvanizing thickness per IS 2633 and IS 6745.
- Enforce site safety work permits (PTW) and fall-arrest systems for working at heights.

---

## 2. Chronological Transmission Line Construction Pipeline

```
TRANSMISSION LINE FIELD EXECUTION LIFECYCLE:
  [Phase 1: Route Survey & Geotechnical Investigation]
        │
        ▼
  [Phase 2: Foundation Civil Works & Stub Setting]
        ├─ Excavation & Subgrade Verification
        ├─ Stub Template Assembly & Precision Alignment
        ├─ Rebar Cage Placement & Shuttering
        └─ Concrete Pouring, Vibration & 14-Day Water Curing
        │
        ▼
  [Phase 3: Superstructure Tower Erection]
        ├─ Member Sorting & Staging at Tower Base
        ├─ Erection (Gin Pole / Mobile Crane / Ground Assembly)
        ├─ Bolt Torquing & Anti-Theft Punch-Burring
        └─ High-Precision Plumbness Survey (Tolerance <= 1:360)
        │
        ▼
  [Phase 4: Conductor & Ground Wire Stringing]
        ├─ Tensioner & Puller Site Setup + Running Grounds
        ├─ Pilot Wire Pulling & Conductor Stringing
        ├─ Optical / Dynamometer Sagging & Clipping-In
        └─ Spacer Damper & Stockbridge Vibration Damper Installation
        │
        ▼
  [Phase 5: Pre-Commissioning Audit & Statutory Energization]
```

---

## 3. Foundation Civil Works & Stub Setting Mechanics

The tower stub angle is the critical structural umbilical cord transferring all superstructure tension, compression, and shear forces into the reinforced concrete foundation. A stub setting error of even $5\text{ mm}$ in elevation or $0.2^{\circ}$ in rake angle will induce massive initial residual stresses during tower assembly, leading to bolted hole mismatches or leg buckling.

```
STUB SETTING TEMPLATE SCHEMATIC (Plan View of 4 Tower Legs):
                     Diagonal Distance D1
        Leg A (Stub) ╔════════════════════════════╗ Leg B (Stub)
              ║      ║ \                        / ║      ║
              ║      ║   \                    /   ║      ║
              ║      ║     \                /     ║      ║
              ║      ║       \  Center    /       ║      ║
              ║      ║         \  Peg   /         ║      ║
              ║      ║           \ (0) /          ║      ║
              ║      ║             \ /            ║      ║
              ║      ║             / \            ║      ║
              ║      ║           /     \          ║      ║
              ║      ║         /         \        ║      ║
              ║      ║       /             \      ║      ║
              ║      ║     /                 \    ║      ║
              ║      ║   /                     \  ║      ║
              ║      ║ /                         \║      ║
        Leg C (Stub) ╚════════════════════════════╝ Leg D (Stub)
                     Diagonal Distance D2
        Tolerance Check: |D1 - D2| <= 3 mm; Elevation Leveling <= 2 mm.
```

### A. Stub Setting Engineering Protocol:
1. **Setting Out & Center Peg Reference:** Establish the permanent tower center peg $(0,0)$ and four offset reference pillars positioned $15\text{ m}$ outside the excavation perimeter using dual-frequency GNSS-RTK and Total Station.
2. **Excavation & Subgrade Verification:**
   - Excavate neat pit volume to specified depth ($D \ge 3.0\text{ m}$).
   - Inspect pit subgrade: confirm $(N_1)_{60}$ matches geotechnical report. If soft silt or water table is encountered, halt work and order soil substitution or pile redesign.
   - Lay $75\text{ mm}$ Plain Cement Concrete (PCC M15 grade) leveling mud mat.
3. **Rigid Steel Stub Setting Template:**
   - Assemble a rigid structural steel space frame jig (stub template) spanning across all four legs.
   - Suspend the four galvanized stub angles into the open pits.
   - Adjust stub rake angle (slope matching tower leg angle, typically $1:8$ to $1:12$).
4. **Mandatory Geometric Survey Tolerances:**
   - **Diagonal Equality:** $|D_1 - D_2| \le \mathbf{3.0\text{ mm}}$.
   - **Center-to-Center Base Width:** $\Delta B \le \mathbf{2.0\text{ mm}}$.
   - **Top-of-Stub Relative Elevation Leveling:** Measured via digital auto-level; maximum differential elevation between any two stubs $\le \mathbf{2.0\text{ mm}}$.
   - **Stub Rake / Angular Alignment:** Out-of-plumb tilt $\le \mathbf{1:500}$.
5. **Rigid Anchoring against Concrete Thrust:**
   Anchor the stub template rigidly to external ground pins using adjustable turnbuckles to prevent displacement under dynamic concrete chute impact or vibrator immersion.

---

### B. Concrete Placement, Vibration & Curing Quality Control:
1. **Batching & Slump Control:**
   - Mix design: Structural concrete Grade M25 or M35 with minimum cement content $\ge 360\text{ kg/m}^3$ and $w/c \le 0.42$.
   - Site Slump: $75\text{ mm}$ to $100\text{ mm}$ (for conventional chute placement) or $150-180\text{ mm}$ (for pumpable mix).
2. **Vibration Protocol:**
   - Use high-frequency needle immersion vibrators ($40\text{ mm}$ to $60\text{ mm}$ needle dia, frequency $\ge 10,000\text{ vpm}$).
   - Insert vibrator needle vertically at a regular grid spacing of $\approx 300\text{ mm}$.
   - Penetrate rapidly into the layer below by $100\text{ mm}$ to weld layers together; maintain insertion for **$10$ to $15$ seconds** until air bubbles cease rising.
   - *Prohibition:* Never drag vibrators horizontally through concrete, as this causes aggregate segregation and localized honeycombing.
3. **Cold Joint Prevention:**
   The base pad and chimney stem must preferably be cast in a **single monolithic continuous pour**. If a construction joint between pad and chimney is unavoidable:
   - Scabble and roughen the joint surface to a minimum $5\text{ mm}$ amplitude while concrete is green.
   - Thoroughly wire-brush, clean, and pre-wet the surface with cement slurry immediately before casting the chimney.
4. **Curing Standard:**
   Continuous wet curing using ponding (on base pads) and double-layer saturated hessian burlap wrapped around chimneys for a minimum of **14 consecutive days** (extended to 21 days in hot, dry, windy weather per IS 456 Clause 13.5). Backfilling must never be executed prior to 14 days of curing.

---

## 4. Tower Superstructure Erection Methodologies & Survey Verification

### A. Comparative Tower Erection Methodologies

| Erection Methodology | Operational Mechanism | Best Application Domain | Plant & Equipment Requirements | Cycle Time per Tower |
|---|---|---|---|---|
| **1. Built-Up / Section-by-Section (Gin Pole)** | A lightweight steel derrick / gin pole ($9-12\text{ m}$ length) is mounted on the tower body and jumped upward panel by panel as steel is bolted. | Standard practice across remote, mountainous, or agricultural terrain with restricted heavy equipment access. | Lightweight gin pole, hand/electric winches, wire rope guys, snatch blocks, manual hauling crews. | **4 to 6 days** (400 kV D/C tower). |
| **2. Mobile Hydraulic Crane Method** | Lattice panels are pre-assembled on the ground and hoisted in large sections ($10-15\text{ m}$ modules) using a high-capacity mobile telescopic crane ($50-100\text{ MT}$). | Flat, accessible terrain along highways, dry plains, or industrial corridors with wide Right-of-Way. | 50T-100T all-terrain telescopic crane, flatbed trailers, rigging slings. | **1 to 2 days** (Fastest method). |
| **3. Ground Assembly & Tipping (Derrick)** | The entire tower (or major body panels) is assembled horizontally flat on the ground and tipped into vertical position using a gin pole / derrick and heavy tractor winches. | Restrained to small single-circuit or sub-transmission towers ($66-132\text{ kV}$) on flat open ground. | Heavy pulling winches, deadman anchors, high-tensile steel tipping wire ropes. | **1 day** (High rigging hazard). |

---

### B. High-Precision Plumbness Survey Protocol
Following complete mechanical assembly and bolt torquing of the tower, structural alignment must be verified prior to conductor stringing:
1. **Instrument Setup:** Position two calibrated electronic Total Stations at right angles ($90^{\circ}$) to each other, set back from the tower base by a distance of at least $1.5 \times$ tower height ($> 75\text{ m}$).
2. **Measurement:** Sight the crosshair from the true geometric center of the four base leg stub pins up to the peak earth wire apex. Measure horizontal lateral sway deflection ($\Delta_x$ and $\Delta_y$).
3. **Codal Acceptance Criteria (IS 5613 Part 3 / Sec 2):**
   The maximum out-of-plumb deviation ($\Delta$) shall not exceed:
   $$\frac{\Delta}{H} \le \frac{1}{360} \implies \Delta_{max} \le \frac{H}{360}$$
   For a $50.0\text{ m}$ tower: $\Delta_{max} \le \frac{50000}{360} = \mathbf{138.9\text{ mm}}$.  
   For a $65.0\text{ m}$ tower: $\Delta_{max} \le \frac{65000}{360} = \mathbf{180.5\text{ mm}}$.

---

### C. Bolted Connections & Torque Tightening Quality Control:
1. **Bolt Grades:** Hot-dip galvanized Grade 5.6 ($f_{ub} = 500\text{ MPa}, f_{yb} = 300\text{ MPa}$) or Grade 8.8 ($f_{ub} = 800\text{ MPa}$).
2. **Calibrated Torque Tightening:**
   All structural bolts must be tightened using calibrated click-type mechanical torque wrenches or pneumatic torque multipliers to specified values:
   - **M16 Bolts (Grade 5.6):** $100\text{ N}\cdot\text{m}$ to $140\text{ N}\cdot\text{m}$.
   - **M20 Bolts (Grade 5.6):** $180\text{ N}\cdot\text{m}$ to $240\text{ N}\cdot\text{m}$.
   - **M24 Bolts (Grade 5.6):** $300\text{ N}\cdot\text{m}$ to $380\text{ N}\cdot\text{m}$.
   - **M20 Bolts (Grade 8.8 HSFG):** $380\text{ N}\cdot\text{m}$ to $450\text{ N}\cdot\text{m}$.
3. **Anti-Theft Thread Burring & Punch Marking:**
   To prevent structural vandalism and illegal unbolting:
   - For all bolts located from ground level up to the bottom cross-arm ($z \le 20-25\text{ m}$): The protruding bolt threads beyond the nut (minimum $2-3$ pitches) must be **center-punch burred** at the nut-bolt root interface.
   - Alternatively, install shear-off anti-theft security nuts or tack-weld the nut to the bolt shank using approved low-hydrogen welding electrodes with immediate cold-galvanizing zinc spray paint.

---

## 5. Conductor Tension Stringing, Sagging & Hardware Execution

### A. Controlled Tension Stringing Methodology
EHV bundle conductors must never be dragged along the ground, as gravel abrasion causes surface micro-scratches that trigger severe corona discharge, radio interference, and premature fatigue cracking.
1. **Tensioner & Puller Setup:**
   Position the hydraulic tensioner (braking machine) and hydraulic puller at opposite ends of the tension section (typically $3$ to $5\text{ km}$, encompassing $8-12$ spans). Tensioner bullwheel diameter must be $\ge 40 \times$ conductor diameter to prevent strand bending fatigue.
2. **Running Grounds (Electrical Safety):**
   Install heavy-duty copper roller running grounds on the conductor immediately adjacent to the tensioner and puller, connected to low-resistance ground rods ($R < 5\,\Omega$) to dissipate induced electrostatic charges and lightning surges.
3. **Anti-Twist Pulling Wire:**
   Pull high-strength braided anti-twist steel pilot wire through neoprene-lined running blocks (travelers) suspended from cross-arms; attach conductor bundle via pulling heads and swivel joints.

```
TENSION STRINGING SETUP:
 [Hydraulic Puller Winch] ── (Pulling Wire) ──► [Tower Running Blocks] ──► [Hydraulic Tensioner Brake]
            │                                                                     │
     [Running Ground]                                                      [Running Ground]
            ▼                                                                     ▼
     (Earth Rod < 5 Ohm)                                                   (Earth Rod < 5 Ohm)
```

---

### B. Sagging Protocols & Temperature Verification
1. **Sag-Board Sighting Method:**
   Select two control spans within the tension section (ideally spans representing $L \approx L_r$, the ruling span). Mount calibrated wooden target sag boards on adjacent tower bodies at calculated distance $S$ below the cross-arm suspension clamp. Sight through a surveyor's level: when the lowest conductor belly kisses the sightline between the two boards, correct sag is achieved.
2. **Dynamometer Tension Verification:**
   Install an in-line calibrated electronic load cell / dynamometer in the pulling bridle. Verify that line tension matches the design stringing chart value at the ambient temperature measured via a thermometer placed inside a scrap conductor sample hung in open air.
3. **Clipping-In Protocol:**
   Conductors must remain in running travelers for at least **24 hours** to allow tension equalization across spans. Conductor clamps, armor rods, and suspension hardware must be installed (clipped-in) within **72 hours** of sagging to prevent traveler groove fatigue.

---

### C. Aeolian Vibration Dampers & Spacer Placement
1. **Stockbridge Vibration Dampers:**
   Aeolian high-frequency low-amplitude vibration ($f = \frac{0.18-0.20 \cdot V}{d} \approx 10-50\text{ Hz}$) causes reverse bending fatigue of aluminum strands at the suspension clamp mouth.
   - Install resonant Stockbridge dampers on each sub-conductor.
   - Damper Placement Distance from Clamp mouth ($s_1$):
     $$s_1 = \frac{0.88 \cdot \lambda_{wave,min}}{2} \approx 0.88 \cdot \left(\frac{1}{2 f_{max}}\right) \sqrt{\frac{T}{m}}$$
     Typically $s_1 = 1.10\text{ m}$ to $1.40\text{ m}$ for ACSR Moose at everyday tension ($22\%$ UTS).
2. **Bundle Spacer Dampers:**
   For twin, quad, or bundle conductors, install aerodynamic spacer-dampers at non-uniform intervals ($35\text{ m}$ to $55\text{ m}$ spacing) to prevent sub-span sub-conductor clashing under electromagnetic short-circuit attractive forces ($I_k^2$).

---

## 6. Quality Assurance, Quality Control (QA/QC) & Inspection Test Plans (ITP)

### Formal Inspection and Test Plan (ITP) Matrix

| Item | Process Stage | Quality Checkpoint | Governing Standard | Acceptance Criteria | Verifying Document | Witness Protocol |
|---|---|---|---|---|---|---|
| **1.0** | **Soil Subgrade** | Pit bottom inspection; bearing level verification. | IS 4091 / Geotech Report | Hard strata reached; $(N_1)_{60} \ge 15$; no uncompacted silt. | Pit Inspection Record | **Hold Point (Client/TPI)** |
| **2.0** | **Stub Setting** | Diagonal check, elevation leveling, stub rake. | IS 5613 (Part 3/Sec 2) | $|D_1 - D_2| \le 3\text{ mm}$; Leveling $\le 2\text{ mm}$; Tilt $\le 1:500$. | Stub Setting Survey Sheet | **Hold Point (Client/TPI)** |
| **3.0** | **Reinforcement** | Rebar dia, spacing, cover, $L_d$ lap anchorage. | IS 456 / BBS Drawing | Cover $\ge 50\text{ mm}$; Spacing $\pm 10\text{ mm}$; $L_d \ge 49\phi$. | Rebar Pre-Pour Checklist | **Hold Point (Consultant)** |
| **4.0** | **Concrete Pour** | Slump, cube casting, vibration, cold joints. | IS 456 / IS 516 | Slump $75-100\text{ mm}$; 6 cubes cast per footing; no voids. | Pour Card / Cube Register | **Witness Point (Client)** |
| **5.0** | **28-Day Strength** | Compressive strength of concrete cubes. | IS 516 / IS 456 | $f_{ck} \ge 25.0\text{ MPa}$ (M25) or $\ge 35.0\text{ MPa}$ (M35). | Lab Test Report | **Review Point (Client)** |
| **6.0** | **Tower Erection** | Plumbness survey, bolt torquing, missing members. | IS 5613 / IS 802 | Tilt $\le 1:360$; M20 torque $180-240\text{ Nm}$; thread burring. | Erection Inspection Card | **Hold Point (Client/TPI)** |
| **7.0** | **Sagging & Tension**| Midspan sag, clearance to ground, temperature. | IS 5613 / CEA Reg. 58 | Sag within $\pm 2.5\%$; Ground clearance $\ge$ statutory limit. | Sagging Measurement Log | **Hold Point (Client/TPI)** |
| **8.0** | **Pre-Charging** | Line clearance, anti-climbing device, danger board. | CEA Safety Reg. 2010 | Complete clearance verification; phase-to-earth $\ge 3.5\text{ m}$. | Pre-Commissioning Certificate | **Hold Point (CEA/Inspector)** |

*Legend: Hold Point = Mandatory formal inspection; work cannot proceed without signed sign-off. Witness Point = Formal notification; inspection conducted if client representative is present.*

---

## 7. Mandatory Material Quality Compliance Testing

### 1. Concrete Compressive Strength Testing (IS 516 / IS 456):
- **Sampling Frequency:** Cast minimum 6 test cubes ($150\text{ mm} \times 150\text{ mm} \times 150\text{ mm}$) per foundation footing (or per $15\text{ m}^3$ of concrete).
- **Testing Schedule:**
  - 3 cubes tested at 7 days: Characteristic strength must reach **$\ge 70\%$** of target ($f_{ck,7d} \ge 17.5\text{ MPa}$ for M25).
  - 3 cubes tested at 28 days: Characteristic strength must satisfy:
    $$f_{mean} \ge f_{ck} + 0.825 \cdot \sigma \quad \text{and} \quad f_{individual} \ge f_{ck} - 3.0\text{ N/mm}^2$$

### 2. Structural Steel Mill Test Certificates (MTC) & Re-Testing:
- Every heat batch of structural steel angles and plates delivered to the fabrication plant must be accompanied by an **EN 10204 Type 3.1 Mill Test Certificate**.
- Physical Re-Testing per Heat: One tensile test, one bend test, and one Charpy V-notch impact test (for sub-zero zones per IS 2062).
  - Tensile Yield Strength: $F_y \ge 250\text{ MPa}$ (E250) or $\ge 350\text{ MPa}$ (E350).
  - Ultimate Tensile Strength: $F_u \ge 410\text{ MPa}$.
  - Elongation at Fracture: $A \ge \mathbf{23.0\%}$ on gauge length $5.65 \sqrt{S_0}$.

### 3. Zinc Galvanizing Quality Testing (IS 2633, IS 6745 & IS 4759):
- All structural steel tower members and fasteners must be hot-dip galvanized after fabrication (cutting, punching, and stamping).
- **Testing Protocols:**
  1. **Mass of Zinc Coating (IS 6745 Gravimetric Method):** Minimum zinc coating weight $\ge \mathbf{610\text{ g/m}^2}$ for steel thickness $\ge 5\text{ mm}$ (equivalent to minimum coating thickness $\ge \mathbf{86\mu\text{m}}$).
  2. **Uniformity of Coating (IS 2633 Preece Test):** The member must withstand at least **6 one-minute dips** in standardized copper sulfate solution without depositing permanent red metallic copper on the steel surface.
  3. **Adhesion Test (IS 4759):** Pivoted hammer test; zinc coating must not flake or peel off under impact blows.

---

## 8. Environmental Health & Safety (EHS) and Site Work Permits

Transmission line construction involves severe hazards: deep excavations, electrocution risks near existing lines, falling from heights, and heavy rigging failures.
1. **Permit to Work (PTW) System:**
   - **Height Work Permit:** Mandatory for any activity above $1.8\text{ m}$. Requires medical fitness certification (vertigo test, blood pressure check) for all tower riggers.
   - **Heavy Lifting Permit:** Mandatory for mobile crane lifts $> 10\text{ MT}$ or any lift crossing roads/canals. Requires crane load chart verification, outrigger mat inspection, and slings testing certificates.
   - **Electrical Shutdown / Line Crossing Permit:** Issued by the Regional Load Despatch Centre (RLDC) when stringing conductors over or adjacent to existing energized EHV lines. Mandates visual gap isolation, earth switches closed, and mobile earths attached.
2. **Fall Arrest & Personal Protective Equipment (PPE):**
   - 100% Tie-Off Policy: All riggers working on towers must wear a **Full-Body Fall Arrest Harness (EN 361)** equipped with dual shock-absorbing lanyards (EN 355) and scaffolding snap hooks.
   - Vertical Lifeline & Fall Arrester: During ladder climbing, riggers must attach to a permanent vertical steel wire rope lifeline using a guided type fall arrester (EN 353-1).

---

## 9. Practical Site Troubleshooting Scenarios

### Scenario 1: Stub Displacement Detected During Concreting
- **Site Condition:** During nighttime pouring of an anchor tower chimney, the concrete transit mixer chute bumped the corner of the stub template. The site supervisor notices that the diagonal check distance $D_1$ changed from $12,450\text{ mm}$ to $12,468\text{ mm}$ ($\Delta = +18\text{ mm}$ error!).
- **Immediate Engineering Action:**
  1. Immediately halt concrete pumping.
  2. Check if concrete has achieved initial set (penetration needle check). If concrete is still fluid (within 45 minutes of batching), loosen template anchor turnbuckles, use mechanical alignment jacks to pull the stub back to true coordinate alignment, and re-tighten turnbuckles.
  3. Re-verify with Total Station: confirm $|D_1 - D_2| \le 3\text{ mm}$ and elevation leveling $\le 2\text{ mm}$.
  4. If concrete has reached initial set ($> 60$ minutes), **STOP CONCRETING ENTIRELY**. Order the immediate removal of all unset concrete, pressure wash rebars and stubs, re-align template, and recast the footing. Never allow concrete to cure around a displaced stub!

### Scenario 2: Conductor Dropping or Traveler Jamming during Pulling
- **Site Condition:** During quad-bundle pulling across a valley, sub-conductor 2 binds inside the running traveler on Tower 42, causing pull line tension to surge rapidly from $25\text{ kN}$ to $65\text{ kN}$.
- **Immediate Engineering Action:**
  1. Automatic hydraulic relief clutch on tensioner/puller must trip instantaneously.
  2. Do not attempt to force the pull with higher tractor winching power (this snaps the cross-arm or cable!).
  3. Secure pulling head with temporary wire rope come-alongs anchored to the tower body.
  4. Send a certified linesman up Tower 42 with fall arrest harness to inspect the running traveler. Free the jammed conductor, inspect outer aluminum strands for gouges or metallurgical deformation (if more than 3 strands are nicked, install an approved repair sleeve per IEEE 951), and resume pulling at slow inching speed ($< 5\text{ m/min}$).

---

## 10. Postgraduate Interview Questions & Follow-Up Reasoning

### Q1: Why is continuous wet curing for 14 days particularly critical for transmission tower chimneys compared to building columns?
**Answer:** In building columns, members operate primarily under massive permanent axial compression ($P_{dead}$), which closes micro-cracks and suppresses tensile cracking. In contrast, transmission tower chimneys operate under cyclic axial uplift tension ($T_{max}$) and severe lateral shear flexure ($V_u h_c$). If chimney concrete suffers plastic shrinkage cracking or incomplete cement hydration due to inadequate curing (e.g., curing for only 3-5 days):
1. **Bond Stress Loss:** Tensile bond strength ($\tau_{bd}$) between concrete and the smooth faces of embedded stub cleats drops by over $40\%$, risking sudden bond-slip pullout.
2. **Permeability & Corrosion:** Incomplete hydration leaves interconnected capillary pore networks. When submerged during monsoon rains, groundwater carrying chlorides and dissolved oxygen migrates directly to the structural steel stub angle. Under cyclic tension, crevice corrosion rapidly attacks the galvanized stub, causing progressive section loss and catastrophic tower overturning failure.

### Q2: How do you verify that conductor sagging has not been distorted by traveler friction across a 10-span tension section?
**Answer:** Over a long tension section ($3-5\text{ km}$), friction in running traveler wheel bearings causes tension to lag: tension is highest near the puller and lowest near the tensioner. To eliminate traveler friction distortion:
1. **Two-Point Sag Verification:** Select two separate control spans—one in the first third of the section (near the puller) and one in the final third (near the tensioner).
2. **Tension Rocking (Over-Pulling):** The conductor is temporarily over-pulled by $5-10\%$ above target tension, and then slowly slacked back to target tension. This "rocking" action spins the traveler wheels, redistributing conductor slack and equalizing tension across all intermediate spans.
3. **Plumb Traveler Check:** Verify that traveler suspension strings hang plumb (vertical) across all intermediate towers. If a traveler is tilted longitudinally by more than $5^{\circ}$, tension is unequalized, requiring mechanical manual adjustment using line come-alongs.

---

## 11. Revision Summary
- Stub setting is the foundation's most critical geometric milestone; tolerances are $|D_1 - D_2| \le 3\text{ mm}$ and leveling $\le 2\text{ mm}$.
- Tower erection plumbness must not exceed $1:360$ ($H/360$) verified by two Total Stations positioned at $90^{\circ}$.
- Bolts must be torque-tightened to codal values ($180-240\text{ Nm}$ for M20) and threads burred/tack-welded below the bottom cross-arm.
- Conductors must be tension-strung without ground dragging; Stockbridge dampers suppress Aeolian vibration fatigue ($10-50\text{ Hz}$).
- Quality control mandates 6 test cubes per footing, MTC verification, zinc galvanizing thickness $\ge 86\mu\text{m}$ ($610\text{ g/m}^2$), and a rigid ITP Hold Point protocol.
