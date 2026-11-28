# M.Tech Thesis & Academic Project Defense: HWRE & CFD

> **Module 11: Thesis and Project Defence**  
> **Target Role:** Engineer (Civil / Structural / Industrial Infrastructure)  
> **Candidate Profile:** M.Tech Civil (Hydraulics & Water Resources Engineering — HWRE) | B.Tech Civil  
> **Core Research Focus:** Hydrodynamics of Submerged Bridge Decks, Scour Mechanisms, Computational Fluid Dynamics (OpenFOAM), Multiphase Free-Surface Hydraulics  
> **Industrial Transferability:** Refinery river water intake sumps, pump approach hydraulics, coastal cooling water outfalls, and pipeline scour

---

## 1. Master Thesis Technical Summary & Governing Physics

- **Title / Topic:** Numerical and Experimental Investigation of Hydrodynamics and Bed Scour around Submerged Structures under High Inundation Conditions.
- **Governing Physical Phenomena:**
  1. **Flow Constriction & Bed Shear Acceleration:** Under submerged conditions, the deck acts as a pressurized orifice/choke, creating a high-velocity jet beneath the lower chord that increases local bed shear stress ($\tau_b$) far beyond the critical Shields shear stress ($\tau_{cr}$).
  2. **Horseshoe & Wake Vortex Dynamics:** Strong adverse pressure gradients on the upstream face induce three-dimensional boundary layer separation, forming a rolling horseshoe vortex system at the base and shedding turbulent wake vortices downstream.
  3. **Wave-Current-Structure Interaction:** Transient free-surface drawdown, hydraulic jump formation downstream of the structure, and recirculation eddies.

---

## 2. Computational Fluid Dynamics (CFD) Methodology & OpenFOAM Architecture

### A. Governing Equations (Incompressible Navier-Stokes):
$$\nabla \cdot \mathbf{u} = 0$$
$$\frac{\partial \mathbf{u}}{\partial t} + (\mathbf{u} \cdot \nabla)\mathbf{u} = -\frac{1}{\rho}\nabla p^* + \nu \nabla^2 \mathbf{u} + \mathbf{g}$$
where $p^*$ is modified dynamic pressure, $\nu$ is kinematic viscosity, and $\mathbf{g}$ is gravitational acceleration.

### B. Turbulence Modeling ($k-\omega\text{ SST}$ Model):
- **Why $k-\omega\text{ SST}$ over Standard $k-\epsilon$?**
  - Standard $k-\epsilon$ performs poorly under adverse pressure gradients and fails to predict boundary layer separation accurately around bluff bodies.
  - Standard $k-\omega$ is highly sensitive to free-stream boundary conditions.
  - **Menter's Shear Stress Transport ($k-\omega\text{ SST}$)** blends the robustness of $k-\omega$ in the near-wall viscous boundary layer with the free-stream independence of $k-\epsilon$ in the outer flow field using a zonal blending function ($F_1$).
  - Accurately captures wall shear stress ($\tau_w = \mu \left.\frac{\partial u}{\partial y}\right|_{wall}$) and separation bubble detachment.

### C. Free-Surface Capture (Volume of Fluid - VOF):
- Solved using the phase fraction $\alpha$ ($0 \le \alpha \le 1$, where $\alpha = 1$ is water, $\alpha = 0$ is air):
  $$\frac{\partial \alpha}{\partial t} + \nabla \cdot (\mathbf{u}\alpha) + \nabla \cdot \left[ \mathbf{u}_r \alpha (1 - \alpha) \right] = 0$$
  where $\mathbf{u}_r$ is an artificial compression velocity to maintain a sharp free-surface interface without numerical diffusion.

### D. Numerical Discretization & Solver Settings:
- **Solver:** `interFoam` / `twoPhaseEulerFoam` in OpenFOAM.
- **Time Discretization:** First-order implicit Euler or second-order backward differencing.
- **Courant-Friedrichs-Lewy (CFL) Condition:**
  $$Co = \frac{|\mathbf{u}| \Delta t}{\Delta x} \le 0.50 - 1.0$$
  Adjustable time stepping enabled to ensure numerical stability during rapid air-water interface deformation.
- **Near-Wall Treatment & Mesh Resolution:**
  - Non-dimensional wall distance $y^+ = \frac{u_\tau y}{\nu}$.
  - To resolve the viscous sublayer without empirical wall functions: $y^+ \le 1.0$ at solid boundaries.
  - For standard high-Reynolds wall functions: $30 \le y^+ \le 300$.

---

## 3. High-Impact Interview Cross-Questioning Defense

### Q1: "How does your M.Tech research on submerged bridge deck scour have any relevance to Engineers India Limited's petrochemical operations?"
- **Model Answer:**
  > *"While my thesis focused on submerged bridge decks, the fundamental physics—namely three-dimensional turbulent flow separation, boundary layer shear stress magnification, and vortex-induced scouring—is identical to several critical infrastructure systems designed by EIL:
  > 
  > 1. **Refinery Raw Water Intake Pump-Sumps (HI 9.8 Standard):** In refinery intake sumps from rivers or seas, improper approach flow geometry creates submerged surface and wall-attached vortices that draw air into pump bells, inducing severe cavitation and impeller failure. My expertise in OpenFOAM hydrodynamic modeling directly enables numerical simulation of sump approach patterns to eliminate dead zones and swirl angles before physical construction.
  > 2. **Subsea & River-Crossing Pipelines:** EIL engineers thousands of kilometers of pipelines across major rivers. Hydrodynamic scour beneath pipelines creates unsupported spans, leading to vortex-induced vibration (VIV) and fatigue rupture. Calculating critical Shields shear stress and local scour depth under flood conditions is directly transferable from my research.
  > 3. **Cooling Tower Basins & Effluent Channels:** Free-surface flow modeling, hydraulic jump energy dissipation, and multiphase oil-water separation dynamics rely directly on the Navier-Stokes and VOF computational frameworks I have mastered."*
