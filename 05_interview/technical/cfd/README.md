# Computational Fluid Dynamics (CFD) Technical Interview Master Guide



This guide establishes the theoretical foundations, finite volume discretization methodologies, turbulence modeling principles, and OpenFOAM/ParaView workflows required for computational fluid dynamics placement interviews.



---



## 1. Governing Equations of Fluid Dynamics



Fluid motion is governed by the conservation laws of mass, linear momentum, and energy:



### A. Continuity Equation (Conservation of Mass)

$$\frac{\partial \rho}{\partial t} + \nabla \cdot (\rho \mathbf{u}) = 0$$

For an incompressible fluid (constant density $\rho = \text{const}$):

$$\nabla \cdot \mathbf{u} = 0 \quad \Longleftrightarrow \quad \frac{\partial u}{\partial x} + \frac{\partial v}{\partial y} + \frac{\partial w}{\partial z} = 0$$



### B. Navier-Stokes Equations (Conservation of Momentum)

For an incompressible Newtonian fluid with constant dynamic viscosity $\mu$:

$$\rho \left( \frac{\partial \mathbf{u}}{\partial t} + (\mathbf{u} \cdot \nabla)\mathbf{u} \right) = -\nabla p + \mu \nabla^2 \mathbf{u} + \rho \mathbf{g}$$

In index notation (Einstein summation convention):

$$\rho \left( \frac{\partial u_i}{\partial t} + u_j \frac{\partial u_i}{\partial x_j} \right) = -\frac{\partial p}{\partial x_i} + \mu \frac{\partial^2 u_i}{\partial x_j \partial x_j} + \rho g_i$$



---



## 2. Turbulence Modeling & RANS Closure



### A. Reynolds Decomposition & RANS

Decomposing instantaneous flow variables into time-averaged and fluctuating parts ($u_i = \overline{u}_i + u'_i$, $p = \overline{p} + p'$):

$$\rho \left( \frac{\partial \overline{u}_i}{\partial t} + \overline{u}_j \frac{\partial \overline{u}_i}{\partial x_j} \right) = -\frac{\partial \overline{p}}{\partial x_i} + \frac{\partial}{\partial x_j} \left( \mu \frac{\partial \overline{u}_i}{\partial x_j} - \rho \overline{u'_i u'_j} \right) + \rho g_i$$

The unclosed term $-\rho \overline{u'_i u'_j}$ is the **Reynolds stress tensor**, introducing 6 additional unknowns (the turbulence closure problem).



### B. Boussinesq Eddy Viscosity Hypothesis

Relates Reynolds stresses linearly to the mean rate of strain tensor:

$$-\rho \overline{u'_i u'_j} = \mu_t \left( \frac{\partial \overline{u}_i}{\partial x_j} + \frac{\partial \overline{u}_j}{\partial x_i} \right) - \frac{2}{3} \rho k \delta_{ij}$$

where $\mu_t = \rho \nu_t$ is turbulent eddy viscosity and $k = \frac{1}{2}\overline{u'_i u'_i}$ is turbulent kinetic energy.



### C. Standard Two-Equation Turbulence Models

1. **$k-\epsilon$ Model:** Solves transport equations for $k$ and turbulence dissipation rate $\epsilon$:

   $$\nu_t = C_\mu \frac{k^2}{\epsilon}$$

   - *Advantage:* Robust, computationally economical, well-calibrated for high-Reynolds number free shear flows.

   - *Limitation:* Poor in adverse pressure gradients, fails to accurately predict separation around bluff bodies.

2. **$k-\omega$ SST Model (Menter):**

   - Employs Wilcox $k-\omega$ in the near-wall region (integrates directly through viscous sublayer without empirical damping functions).

   - Blends into standard $k-\epsilon$ in the freestream using a hyperbolic tangent blending function $F_1$.

   - Incorporates a shear stress limiter in the eddy viscosity formulation to prevent overprediction of turbulent stresses in adverse pressure gradients:

     $$\nu_t = \frac{a_1 k}{\max(a_1 \omega, S F_2)}$$

   - *Interview Highlight:* Primary choice for submerged obstacle flows, aerofoils, and bridge deck vortex shedding [SRC-CFD02].



---



## 3. Finite Volume Method (FVM) & Discretization



### A. Control Volume Integration

Integrating a general convection-diffusion transport equation over a control volume $V_P$:

$$\int_{V_P} \frac{\partial (\rho \phi)}{\partial t} dV + \int_{A_P} (\rho \mathbf{u} \phi) \cdot d\mathbf{A} = \int_{A_P} (\Gamma \nabla \phi) \cdot d\mathbf{A} + \int_{V_P} S_\phi dV$$

Using Gauss's Divergence Theorem:

$$\frac{\partial (\rho \phi)_P}{\partial t} V_P + \sum_f F_f \phi_f = \sum_f D_f (\nabla \phi)_f \cdot \mathbf{S}_f + S_P V_P$$



### B. Numerical Convection Schemes

- **Central Differencing:** 2nd-order accurate ($O(\Delta x^2)$). Susceptible to unphysical spatial oscillations when cell Peclet number $Pe = \rho u \Delta x / \Gamma > 2$.

- **Upwind Differencing (UD):** 1st-order accurate ($O(\Delta x)$). Unconditionally stable and bounded, but introduces severe artificial numerical diffusion that smears shear layers.

- **TVD / Bounded Schemes (`vanLeer`, `limitedLinear`):** Preserves second-order accuracy in smooth regions while applying flux limiters near steep gradients to satisfy monotonicity conditions [SRC-CFD02].



### C. Pressure-Velocity Coupling Algorithms

1. **SIMPLE (Semi-Implicit Method for Pressure-Linked Equations):** Steady-state iterative solver. Solves momentum equations with guessed pressure, derives a pressure-correction equation from continuity, and applies under-relaxation ($
lpha_p \approx 0.3, \alpha_u \approx 0.7$).

2. **PISO (Pressure-Implicit with Splitting of Operators):** Unsteady, non-iterative transient solver using predictor-corrector sequence with 2 or more pressure corrections per time step.

3. **PIMPLE:** Combined SIMPLE-PISO algorithm used in OpenFOAM (`pimpleFoam`) allowing larger time steps ($Co > 1$) by running outer SIMPLE iterations within each transient PISO time step.



---



## 4. OpenFOAM Architecture & Best Practices



### A. Case Directory Structure

- `0/`: Boundary and initial condition fields (`U`, `p_rgh`, `k`, `omega`, `nut`, `alpha.water`).

- `constant/`: Physical transport properties (`transportProperties`), turbulence model selection (`turbulenceProperties`), and computational mesh (`polyMesh/`).

- `system/`: Numerical controls (`controlDict`: time step, write intervals, CFL limits), discretization schemes (`fvSchemes`), and linear equation matrix solvers (`fvSolution`: PCG, PBiCGStab, GAMG).



### B. Stability & Convergence Checks

- **Courant Number (CFL Condition):**

  $$Co = \frac{u \Delta t}{\Delta x} \le 1.0$$

- **Residual Monitoring:** Normalized momentum and pressure residuals should drop below $10^{-5}$ for engineering convergence.

- **Mesh Quality Metrics:** Non-orthogonality $< 70^\circ$, skewness $< 4.0$, aspect ratio $< 100$ in boundary layer.



---



## 5. Traceable Reference Citations



- **[SRC-CFD01]** Anderson, J. D., *Computational Fluid Dynamics: The Basics with Applications*, McGraw-Hill.

- **[SRC-CFD02]** Versteeg, H. K., and Malalasekera, W., *An Introduction to Computational Fluid Dynamics: The Finite Volume Method*, 2nd Ed., Pearson.

- **[VID-CFD01]** Muralidhar, K., *Computational Fluid Dynamics*, NPTEL Video Series, IIT Kanpur.

- **[DOC-OPENFOAM]** OpenFOAM Foundation, *OpenFOAM User & Programmer Guide*.

