# Manufacturing Operations, OEE & Futurefactory Dynamics

> **Location:** Futurefactory, Pochampalli, Krishnagiri District, Tamil Nadu.  
> **Key Disciplines:** Industrial Engineering, Little's Law, Line Balancing, Theory of Constraints.

---

## 1. Overall Equipment Effectiveness (OEE) Framework

OEE is the primary operational metric monitored by the Founder's Office:

$$\text{OEE} = A \times P \times Q$$

```text
1. AVAILABILITY (A):
   A = (Operating Time) / (Planned Production Time)
   - Losses: Unplanned machine breakdowns, robot tool changeover, material starvation.
   - Futurefactory Target: >= 92%

2. PERFORMANCE RATE (P):
   P = (Total Output x Ideal Cycle Time) / (Operating Time)
   - Losses: Micro-stoppages (<2 mins), robot slow-running, operator pacing delay.
   - Futurefactory Target: >= 90%

3. QUALITY RATE (Q):
   Q = (Good Units Produced) / (Total Units Started)
   - Losses: End-of-line electrical test failures, paint scratches, weld rework.
   - Futurefactory Target: >= 98.5%

WORLD-CLASS OEE BENCHMARK: 0.92 x 0.90 x 0.985 = 81.5%
```

---

## 2. Little's Law & Assembly Line Throughput

$$L = \lambda \times W$$
- $L$ = Work-in-Progress (WIP) on the assembly conveyor.
- $\lambda$ = Throughput rate (units per hour).
- $W$ = Total manufacturing lead time (hours from chassis stamping to rollout).

### Takt Time vs. Cycle Time Balancing
$$\text{Takt Time} = \frac{\text{Net Available Working Time per Shift}}{\text{Customer Demand per Shift}}$$
- If demand is 800 scooters across two 8-hour shifts (960 minutes):
  $$\text{Takt Time} = \frac{960 \times 60\text{ seconds}}{800} = 72\text{ seconds per scooter}$$
- Every workstation along the assembly line must complete its standardized work in $\le 72\text{ seconds}$ to prevent line starvation or pile-up.
