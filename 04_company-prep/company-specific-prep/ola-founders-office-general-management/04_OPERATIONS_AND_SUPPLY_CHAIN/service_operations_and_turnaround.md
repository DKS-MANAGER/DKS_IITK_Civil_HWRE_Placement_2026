# Service Operations, MTTR Turnaround & Queueing Theory

> **Context:** Resolving the after-sales turnaround bottleneck and executing the #HyperService mandate.

---

## 1. Queueing Theory Diagnostics: M/M/c Service Node Model

A regional service center operates as a multi-server queue ($M/M/c$):
- $\lambda$ = Arrival rate of scooters requiring service (e.g. 24 scooters/day).
- $\mu$ = Service completion rate per technician bay (e.g. 4 scooters/day).
- $c$ = Number of active technician bays.
- Server Utilization:
  $$\rho = \frac{\lambda}{c \times \mu}$$

### The Non-Linear Wait Time Explosion
When utilization $\rho \to 1.0$, average customer queue length and wait time ($W_q$) explode asymptotically:

$$W_q \propto \frac{\rho}{1 - \rho}$$

```text
Utilization rho = 0.70 --> Average wait time = 2.3 hours
Utilization rho = 0.85 --> Average wait time = 5.7 hours
Utilization rho = 0.95 --> Average wait time = 19.0 hours (Catastrophic Backlog!)
```

**Founder's Office Rule:** Never run service bays above 82% utilization without deploying dynamic overflow capacity (Mobile Service Vans).

---

## 2. The 48-Hour Turnaround Protocol (Triage Architecture)

```text
SCOOTER ARRIVAL AT SERVICE HUB
       |
       v
FAST-TRACK TRIAGE BAY (15 Mins Non-Destructive OBD Telemetry Diagnostics)
       |
       +---> CATEGORY A: Software OTA / Brake Adjustment / Mirror Replacement
       |     SLA: < 2 Hours (Customer waits in lounge)
       |
       +---> CATEGORY B: Suspension / Wiring Harness / Throttle Sensor Swap
       |     SLA: < 24 Hours (Dedicated repair bay, pre-kitted parts cart)
       |
       +---> CATEGORY C: Battery Pack Thermal Fault / Structural Frame Fracture
             SLA: < 48 Hours (Customer issued loaner scooter; pack sent to Regional Hub)
```
