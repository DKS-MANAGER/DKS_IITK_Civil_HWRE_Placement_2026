# Sag-Tension Analysis: Catenary Mechanics & Thermal Behavior

> **Scope:** Theoretical derivation and numerical analysis of conductor sag and tension under dead load, wind pressure, ice loading, and extreme conductor operating temperatures `[STANDARD]` `[TEXTBOOK]`.

---

## 1. Catenary Formulation vs. Parabolic Approximation

A flexible conductor suspended between two supports hangs under its own weight in a **catenary curve**:

```
      Support A                                   Support B
          \                                           /
           \                                         /
            \                                       /
             \                  Sag (S)            /
              \                    │              /
               \                   ▼             /
                ───────────────────●─────────────
                               Lowest Point
               ◄────────────── Span (L) ────────►
```

### Exact Catenary Formulation
Let origin $(0,0)$ be the lowest point of the conductor sag curve. The governing differential equation of equilibrium is:
$$\frac{d^2 y}{dx^2} = \frac{w}{T_0} \sqrt{1 + \left(\frac{dy}{dx}\right)^2}$$
Integrating with boundary condition $dy/dx = 0$ at $x = 0$:
$$y(x) = \frac{T_0}{w} \left[\cosh\left(\frac{w x}{T_0}\right) - 1\right] = c \left[\cosh\left(\frac{x}{c}\right) - 1\right]$$
where:
- $T_0$ = Horizontal conductor tension at lowest point ($\text{N}$).
- $w$ = Resultant weight of conductor per unit length ($\text{N/m}$).
- $c = T_0 / w$ = Catenary parameter ($\text{m}$).

The maximum sag $S$ for level supports of span $L$ (at $x = L/2$) is:
$$S = c \left[\cosh\left(\frac{L}{2c}\right) - 1\right]$$
Total conductor curve length $\mathcal{L}$:
$$\mathcal{L} = 2 c \sinh\left(\frac{L}{2c}\right)$$

### Parabolic Approximation
Using Taylor series expansion $\cosh(u) = 1 + \frac{u^2}{2!} + \frac{u^4}{4!} + \dots$:
$$S \approx c \left[\frac{(L/2c)^2}{2}\right] = \frac{w L^2}{8 T_0}$$
$$\mathcal{L} \approx L + \frac{8 S^2}{3 L} = L + \frac{w^2 L^3}{24 T_0^2}$$
- **Accuracy Limits:** For normal transmission spans ($L \le 400 - 500\text{ m}$) where sag ratio $S/L \le 0.05$, error between parabolic approximation and exact catenary is $< 0.1\%$. For river crossings or long spans ($L > 800\text{ m}$), exact catenary must be used.

---

## 2. Unequal Support Elevations (Hillside Spans)

When towers are situated at different elevations with vertical difference $h$ and horizontal span $L$:

```
                                          Support B (Elevation h)
                                              ▲
                                             /│
                                            / │
     Support A                             /  │
         ▲                                /   │
          \                              /    │
           \              Lowest Point  /     │
            \                  ▼       /      │
             ──────────────────●───────       │
             ◄────── x1 ──────►◄───── x2 ────►│
             ◄─────────────── L ─────────────►
```

The position of the lowest point measured from the lower support A is:
$$x_1 = \frac{L}{2} - \frac{T_0 h}{w L}$$
$$x_2 = \frac{L}{2} + \frac{T_0 h}{w L}$$
Maximum sags relative to supports A and B are:
$$S_1 = \frac{w x_1^2}{2 T_0}, \quad S_2 = \frac{w x_2^2}{2 T_0}$$
- **Critical Danger (Uplift):** If the elevation difference $h$ is very large such that $\frac{T_0 h}{w L} > \frac{L}{2}$, then $x_1 < 0$. The vertex lies outside the span entirely, meaning conductor pulls vertically upwards at Support A, causing insulator uplift!

---

## 3. Conductor State Change Equation (Governing Equation)

As weather conditions transition from State 1 (e.g., Cold wind / Stringing: $T_1, t_1, w_1$) to State 2 (e.g., Maximum hot summer temperature: $T_2, t_2, w_2$), the unstressed conductor length changes due to thermal expansion and elastic elongation:
$$\Delta \mathcal{L} = \mathcal{L}_2 - \mathcal{L}_1 = \mathcal{L}_{elastic} + \mathcal{L}_{thermal}$$
$$\left(L + \frac{w_2^2 L^3}{24 T_2^2}\right) - \left(L + \frac{w_1^2 L^3}{24 T_1^2}\right) = \frac{(T_2 - T_1) L}{A E} + \alpha (t_2 - t_1) L$$
Rearranging into the standard cubic **Change of State Equation**:
$$T_2^2 \left[T_2 + \left(\frac{w_1^2 L^2 A E}{24 T_1^2} + \alpha (t_2 - t_1) A E - T_1\right)\right] = \frac{w_2^2 L^2 A E}{24}$$
This cubic equation in $T_2$ is solved numerically (e.g., Newton-Raphson method) to determine the conductor tension $T_2$ and subsequent hot sag $S_2 = \frac{w_2 L^2}{8 T_2}$.

---

## 4. Resultant Load Under Transverse Wind & Ice

When transverse wind acts on a conductor, the total resultant load per meter $w_r$ is the vector sum:
$$w_v = w_c + w_{ice} \quad (\text{Vertical dead weight, N/m})$$
$$w_h = P_{wind} \cdot (d + 2 t_{ice}) \quad (\text{Horizontal wind force, N/m})$$
$$w_r = \sqrt{w_v^2 + w_h^2}$$
The conductor catenary swings into an inclined plane at an angle $\theta$ to the vertical:
$$\theta = \arctan\left(\frac{w_h}{w_v}\right)$$
The inclined sag is $S_{inclined} = \frac{w_r L^2}{8 T_0}$, and vertical sag is $S_{vertical} = S_{inclined} \cos\theta$.
