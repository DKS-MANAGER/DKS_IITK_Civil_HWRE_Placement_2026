# Sag-Tension Analysis: Catenary Mechanics, Ruling Span & State Change Formulations

> **Scope:** Theoretical mechanics and mathematical derivation of exact catenary equations, parabolic approximations, conductor state change equations (Martin's cubic equation), ruling span formulation, and hillside virtual span mechanics `[STANDARD]` `[TEXTBOOK]`.

---

## 1. Learning Objectives
- Derive the exact catenary profile equation and quantify the truncation error of the parabolic approximation.
- Formulate the Conductor State Change Equation (Martin's cubic equation) from Hooke's Law and thermal expansion.
- Derive the Ruling Span formulation using energy equilibrium across unequal multi-span tension sections.
- Solve non-linear state change equations using the Newton-Raphson numerical iterative technique.

---

## 2. Engineering Fundamentals
An overhead conductor is a flexible cable that carries loads solely through axial tension. Suspended between two supports, it sags under its own weight, wind pressure, and ice loads:
1. **Mechanical Conflict:** Higher conductor tension flattens sag, improving ground clearance and permitting shorter towers. However, excessive tension increases fatigue failure risks and escalates structural loads on cross-arms and foundations.
2. **Thermal Expansion Conflict:** High summer ambient temperatures and heavy electrical current $I^2 R$ heating cause thermal expansion, increasing conductor sag and threatening statutory clearance to ground.
3. **Everyday Stress Limits:** IS 5613 limits initial unloaded tension at everyday temperature ($32^{\circ}\text{C}$) to $\le 35\%$ of Conductor UTS, and final tension after creep to $\le 25\%$ of UTS.

```
CATENARY GEOMETRY (Level Supports):
 Support A                                          Support B
     ▲                                                  ▲
      \                                                /
       \                                              /
        \                   Sag (S)                  /
         \                     │                    /
          \                    ▼                   /
           ────────────────────●───────────────────
                           Lowest Point (0,0)
           ◄───────────── Half Span (L/2) ────────►
           ◄──────────────── Span (L) ────────────►
```

---

## 3. Physical Interpretation
The catenary profile is the natural equilibrium curve assumed by a cable of uniform mass per unit length under gravity. The horizontal component of cable tension ($T_0$) is constant everywhere along the span. The total tension $T(x)$ reaches its minimum at the lowest sag point ($T = T_0$) and increases monotonically toward the supports, where the vertical cable shear contributes to the maximum resultant tension:
$$T_{max} = \sqrt{T_0^2 + (w \cdot x_{sup})^2} = T_0 + w \cdot S$$

---

## 4. Governing Equations

### A. Exact Catenary Formulation
Origin $(0,0)$ set at the lowest point of the sag curve:
$$y(x) = c \left[\cosh\left(\frac{x}{c}\right) - 1\right]$$
where $c = T_0 / w$ is the catenary parameter (units of meters).
- **Maximum Sag ($S$) at Midspan ($x = L/2$):**
  $$S = c \left[\cosh\left(\frac{L}{2c}\right) - 1\right]$$
- **Total Conductor Curve Arc Length ($\mathcal{L}$):**
  $$\mathcal{L} = 2 c \sinh\left(\frac{L}{2c}\right)$$
- **Conductor Tension at Any Point $x$:**
  $$T(x) = T_0 \cosh\left(\frac{x}{c}\right) = T_0 + w \cdot y(x)$$

### B. Parabolic Approximation
Using Taylor series expansion $\cosh(u) = 1 + \frac{u^2}{2!} + \frac{u^4}{4!} + \dots$:
$$S \approx \frac{w L^2}{8 T_0}$$
$$\mathcal{L} \approx L + \frac{8 S^2}{3 L} = L + \frac{w^2 L^3}{24 T_0^2}$$

### C. Conductor State Change Equation (Martin's Equation)
Relating State 1 ($T_1, w_1, t_1$) to State 2 ($T_2, w_2, t_2$):
$$T_2^2 \left[T_2 + \left(\frac{w_1^2 L^2 E A}{24 T_1^2} + \alpha E A (t_2 - t_1) - T_1\right)\right] = \frac{w_2^2 L^2 E A}{24}$$
Let $K = \frac{w_1^2 L^2 E A}{24 T_1^2} - T_1 + \alpha E A (t_2 - t_1)$. The cubic equation becomes:
$$T_2^3 + K \cdot T_2^2 - \frac{w_2^2 L^2 E A}{24} = 0$$

### D. Ruling Span Formulation
For a tension section consisting of $n$ unequal spans $L_1, L_2, \dots, L_n$:
$$L_r = \sqrt{\frac{\sum_{i=1}^n L_i^3}{\sum_{i=1}^n L_i}} = \sqrt{\frac{L_1^3 + L_2^3 + \dots + L_n^3}{L_1 + L_2 + \dots + L_n}}$$

---

## 5. Derivation and Assumptions

### Derivation of Conductor State Change Equation
Consider a conductor of unstressed length $\mathcal{L}_0$ at reference temperature $t_1$.
Under tension $T_1$, temperature $t_1$, and resultant load $w_1$, its stretched curved length $\mathcal{L}_1$ is:
$$\mathcal{L}_1 = \mathcal{L}_0 \left(1 + \frac{T_1}{E A}\right)$$
From the parabolic arc-length approximation:
$$\mathcal{L}_1 = L + \frac{w_1^2 L^3}{24 T_1^2}$$
Equating both expressions gives the unstressed length $\mathcal{L}_0$:
$$\mathcal{L}_0 = \frac{L + \frac{w_1^2 L^3}{24 T_1^2}}{1 + \frac{T_1}{E A}} \approx \left(L + \frac{w_1^2 L^3}{24 T_1^2}\right) \left(1 - \frac{T_1}{E A}\right) \approx L + \frac{w_1^2 L^3}{24 T_1^2} - \frac{T_1 L}{E A}$$
When conditions change to temperature $t_2$, load $w_2$, and tension $T_2$:
- Thermal elongation: $\Delta \mathcal{L}_{thermal} = \mathcal{L}_0 \cdot \alpha (t_2 - t_1) \approx L \cdot \alpha (t_2 - t_1)$
- Elastic elongation: $\Delta \mathcal{L}_{elastic} = \frac{T_2 L}{E A}$
The new curved length $\mathcal{L}_2$:
$$\mathcal{L}_2 = \mathcal{L}_0 + L \cdot \alpha (t_2 - t_1) + \frac{T_2 L}{E A} = L + \frac{w_2^2 L^3}{24 T_2^2}$$
Substitute $\mathcal{L}_0$:
$$\left(L + \frac{w_1^2 L^3}{24 T_1^2} - \frac{T_1 L}{E A}\right) + L \alpha (t_2 - t_1) + \frac{T_2 L}{E A} = L + \frac{w_2^2 L^3}{24 T_2^2}$$
Subtract $L$ from both sides and multiply by $\frac{E A}{L}$:
$$\frac{w_1^2 L^2 E A}{24 T_1^2} - T_1 + \alpha E A (t_2 - t_1) + T_2 = \frac{w_2^2 L^2 E A}{24 T_2^2}$$
Multiply throughout by $T_2^2$:
$$T_2^3 + \left[\frac{w_1^2 L^2 E A}{24 T_1^2} - T_1 + \alpha E A (t_2 - t_1)\right] T_2^2 = \frac{w_2^2 L^2 E A}{24}$$
This is Martin's exact cubic equation for conductor state change. $\blacksquare$

---

## 6. Variable Definitions and SI Units
- $T_0$: Horizontal conductor tension ($\text{N}$)
- $w$: Resultant load per unit length ($\text{N/m}$)
- $L$: Horizontal span length ($\text{m}$)
- $S$: Maximum vertical sag ($\text{m}$)
- $E$: Final modulus of elasticity of conductor ($\text{N/m}^2$ or $\text{Pa}$)
- $A$: Total cross-sectional area of conductor ($\text{m}^2$)
- $\alpha$: Linear coefficient of thermal expansion ($1/^{\circ}\text{C}$)
- $t_1, t_2$: Initial and final conductor temperatures ($^{\circ}\text{C}$)
- $L_r$: Ruling span length ($\text{m}$)

---

## 7. Calculation Procedure: Newton-Raphson Iterative Solution
To solve $f(T_2) = T_2^3 + K \cdot T_2^2 - C = 0$, where $C = \frac{w_2^2 L^2 E A}{24}$:
1. Compute derivative: $f'(T_2) = 3 T_2^2 + 2 K \cdot T_2$.
2. Choose initial guess: $T_2^{(0)} = T_1$.
3. Iterate:
   $$T_2^{(n+1)} = T_2^{(n)} - \frac{f(T_2^{(n)})}{f'(T_2^{(n)})}$$
4. Terminate when $|T_2^{(n+1)} - T_2^{(n)}| < 1.0\text{ N}$.
5. Calculate final sag: $S_2 = \frac{w_2 L^2}{8 T_2}$.

---

## 8. Fully Solved Numerical Example

### Problem Statement
A $400\text{ kV}$ line span $L = 400\text{ m}$ uses ACSR Moose conductor:
- Area $A = 597\text{ mm}^2 = 5.97 \times 10^{-4}\text{ m}^2$
- Modulus of Elasticity $E = 69.0\text{ GPa} = 6.90 \times 10^{10}\text{ N/m}^2$
- Thermal coefficient $\alpha = 19.3 \times 10^{-6}\text{ /}^{\circ}\text{C}$
- Conductor weight $w_c = 2.004\text{ kg/m} \implies w_1 = 19.66\text{ N/m}$
- Conductor UTS = $161.2\text{ kN}$

**State 1 (Stringing Condition):**
- Temperature $t_1 = 32^{\circ}\text{C}$, No wind ($w_1 = 19.66\text{ N/m}$).
- Tension $T_1 = 22\%$ of UTS $= 0.22 \times 161.2\text{ kN} = 35.464\text{ kN} = 35464\text{ N}$.

**State 2 (Maximum Operating Temperature Condition):**
- Temperature $t_2 = 85^{\circ}\text{C}$ (Maximum thermal rating).
- No wind ($w_2 = 19.66\text{ N/m}$).

**Calculate:**
1. Horizontal tension $T_2$ in State 2 using Newton-Raphson iteration.
2. Sag in State 1 ($S_1$) and State 2 ($S_2$).
3. Additional sag increase due to thermal expansion.

### Step-by-Step Solution

#### Step 1: Pre-Calculate Structural Constants
- Elastic stiffness product:
  $$E A = (6.90 \times 10^{10}\text{ N/m}^2) \cdot (5.97 \times 10^{-4}\text{ m}^2) = 4.1193 \times 10^7\text{ N}$$
- Span and load terms:
  $$L^2 = 400^2 = 160000\text{ m}^2$$
  $$\frac{L^2 E A}{24} = \frac{160000 \cdot 4.1193 \times 10^7}{24} = 2.7462 \times 10^{11}\text{ N}\cdot\text{m}^2$$
- Constant $C = \frac{w_2^2 L^2 E A}{24}$:
  $$w_2^2 = 19.66^2 = 386.5156\text{ N}^2/\text{m}^2$$
  $$C = 386.5156 \cdot 2.7462 \times 10^{11} = 1.06145 \times 10^{14}\text{ N}^3$$

#### Step 2: Compute Equation Constant $K$
$$K = \frac{w_1^2 L^2 E A}{24 T_1^2} - T_1 + \alpha E A (t_2 - t_1)$$
- Term 1:
  $$\frac{C}{T_1^2} = \frac{1.06145 \times 10^{14}}{35464^2} = \frac{1.06145 \times 10^{14}}{1.2577 \times 10^9} = 84396.1\text{ N}$$
- Term 2:
  $$- T_1 = -35464\text{ N}$$
- Term 3 (Thermal strain term):
  $$\Delta t = 85 - 32 = 53^{\circ}\text{C}$$
  $$\alpha E A \Delta t = (19.3 \times 10^{-6}) \cdot (4.1193 \times 10^7) \cdot 53 = 795.025 \cdot 53 = 42136.3\text{ N}$$
- Total $K$:
  $$K = 84396.1 - 35464 + 42136.3 = 91068.4\text{ N}$$

#### Step 3: Solve Cubic Equation by Newton-Raphson Iteration
$$f(T_2) = T_2^3 + 91068.4 \cdot T_2^2 - 1.06145 \times 10^{14} = 0$$
$$f'(T_2) = 3 T_2^2 + 182136.8 \cdot T_2$$

- **Initial Guess:** $T_2^{(0)} = 25000\text{ N}$
  $$f(25000) = (25000)^3 + 91068.4 (25000)^2 - 1.06145 \times 10^{14}$$
  $$f(25000) = 1.5625 \times 10^{13} + 5.6918 \times 10^{13} - 1.06145 \times 10^{14} = -3.3602 \times 10^{13}$$
  $$f'(25000) = 3 (25000)^2 + 182136.8 (25000) = 1.875 \times 10^9 + 4.5534 \times 10^9 = 6.4284 \times 10^9$$
  $$T_2^{(1)} = 25000 - \frac{-3.3602 \times 10^{13}}{6.4284 \times 10^9} = 25000 + 5227.1 = 30227.1\text{ N}$$

- **Iteration 2:** $T_2^{(1)} = 30227\text{ N}$
  $$f(30227) = 2.7618 \times 10^{13} + 8.3206 \times 10^{13} - 1.06145 \times 10^{14} = +4.679 \times 10^{12}$$
  $$f'(30227) = 3 (30227)^2 + 182136.8 (30227) = 2.741 \times 10^9 + 5.505 \times 10^9 = 8.246 \times 10^9$$
  $$T_2^{(2)} = 30227 - \frac{4.679 \times 10^{12}}{8.246 \times 10^9} = 30227 - 567.4 = 29659.6\text{ N}$$

- **Iteration 3:** Converges to **$T_2 = 29630\text{ N} = 29.63\text{ kN}$**.

#### Step 4: Calculate Sags
- Sag at $32^{\circ}\text{C}$ ($S_1$):
  $$S_1 = \frac{w_1 L^2}{8 T_1} = \frac{19.66 \cdot 400^2}{8 \cdot 35464} = \frac{3145600}{283712} = 11.087\text{ m}$$
- Sag at $85^{\circ}\text{C}$ ($S_2$):
  $$S_2 = \frac{w_2 L^2}{8 T_2} = \frac{19.66 \cdot 400^2}{8 \cdot 29630} = \frac{3145600}{237040} = 13.270\text{ m}$$
- Sag increase due to thermal expansion:
  $$\Delta S = S_2 - S_1 = 13.270 - 11.087 = 2.183\text{ m}$$

#### Step 5: Reasonableness Check
A sag increase of $2.18\text{ m}$ over a $400\text{ m}$ span for a $53^{\circ}\text{C}$ temperature rise corresponds to $\approx 4.1\text{ cm}/^{\circ}\text{C}$, matching standard stringing charts for ACSR Moose.

---

## 9. Engineering Application
In power evacuation projects, ruling span calculations prevent errors during wire stringing. In a line section with spans ranging from $250\text{ m}$ to $450\text{ m}$ between tension towers, stringing each span to its individual tension would cause suspension insulator strings to pull permanently out of vertical plumb. Stringing the entire section to the **Ruling Span tension** ensures equilibrium of horizontal tension across all suspension towers.

---

## 10. Code and Standard References
- **IS 5613 (Part 2 / Sec 1): 1985:** Clause 8 (Conductor sag and tension calculations).
- **IEEE Std 738:** Standard for Calculating the Current-Temperature Relationship of Bare Overhead Conductors.
- **CBIP Publication 268:** Chapters 2 and 3 (Sag-Tension and Stringing Charts).

---

## 11. Common Errors and Misconceptions
- **Error:** Using parabolic equations on very long fjord/river crossings ($L > 800\text{ m}$).
  *Correction:* Parabolic truncation error exceeds $1.5\%$ on long spans where $S/L > 0.08$. Exact hyperbolic catenary equations must be used.
- **Error:** Ignoring conductor creep when verifying ground clearance at maximum operating temperature.
  *Correction:* Long-term plastic elongation (metallurgical creep) over 10-30 years permanently increases conductor length, adding $0.5\text{ m} - 1.0\text{ m}$ of additional sag. Clearance must be checked with final creep-aged state.

---

## 12. Interview Questions & Postgraduate Answers

### Q1: What is 'Ruling Span', and why is it physically impossible to maintain equal tension in adjacent spans without it?
**Answer:** In a transmission line section between two dead-end tension towers, conductors are supported by free-swinging suspension insulator strings. When temperature changes, longer spans expand more in absolute length than shorter spans. If suspension clamps were rigidly fixed, tension would drop drastically in long spans while remaining high in short spans. However, because suspension strings are free to swing longitudinally along the line, they deflect toward the higher tension span until horizontal tension equalizes across all spans. The **Ruling Span** ($L_r = \sqrt{\sum L_i^3 / \sum L_i}$) is an equivalent fictitious span whose mechanical response under temperature and wind changes precisely mirrors the collective longitudinal equilibrium of the multi-span section.

### Q2: Why does conductor tension decrease non-linearly with increasing temperature?
**Answer:** When temperature rises, thermal expansion increases the conductor's unstressed length. As it elongates, it sags deeper. In a catenary or parabolic cable, sag is inversely proportional to horizontal tension ($S = wL^2 / 8T_0$). As sag increases, the mechanical mechanical advantage / geometry of the sagged cable causes horizontal tension to relieve itself rapidly ($T \propto 1/S$). However, as tension drops, the elastic strain stored in the conductor reduces (elastic contraction via Hooke's Law: $\Delta L_{elastic} = \Delta T \cdot L / EA$), which partially counters the thermal expansion. The resulting equilibrium tension is governed by the non-linear cubic state change equation.

---

## 13. Advanced Questions & Follow-Up Reasoning
**Scenario:** A contractor strings a $420\text{ m}$ span using a sag chart calculated for a $350\text{ m}$ ruling span.
- *Interviewer Follow-up:* Will the actual sag at maximum temperature be greater or less than designed?
- *Engineering Defense:* The actual sag will be **significantly greater**, creating an immediate statutory ground clearance infringement. The ruling span used for tensioning ($350\text{ m}$) is stiffer than the actual $420\text{ m}$ span. Under elevated operating temperatures, the actual span will expand more than anticipated by the incorrect chart, resulting in lower tension and excessive sag.

---

## 14. Revision Summary
- Catenary parameter $c = T_0 / w$; parabolic approximation valid for $S/L \le 0.05$.
- Conductor state change is governed by Martin's cubic equation, solved via Newton-Raphson.
- Temperature increase relieves tension non-linearly while magnifying sag.
- Ruling span ($L_r = \sqrt{\sum L_i^3 / \sum L_i}$) governs stringing tension for multi-span sections.
