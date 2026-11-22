# High-Density Executive Cheat Sheet & Formula Bank

> **Target Role:** Ola Founder's Office - General Management  
> **Master Reference:** Mathematical formulas, operating boundary conditions, financial ratios, and industrial engineering principles governing high-velocity hardware and technology platforms.

---

## 1. Operations & Industrial Engineering Formulas

### Overall Equipment Effectiveness (OEE)
$$\text{OEE} = \text{Availability (A)} \times \text{Performance (P)} \times \text{Quality (Q)}$$
- **Availability ($A$):** $\frac{\text{Operating Time}}{\text{Planned Production Time}} = \frac{\text{Planned Time} - \text{Downtime}}{\text{Planned Time}}$
- **Performance ($P$):** $\frac{\text{Ideal Cycle Time} \times \text{Total Units Produced}}{\text{Operating Time}}$
- **Quality ($Q$):** $\frac{\text{Good Units Passed First Time}}{\text{Total Units Produced}}$
- *World-Class Benchmark:* $A \ge 90\%, P \ge 95\%, Q \ge 99.9\% \implies \mathbf{\text{OEE} \ge 85\%}$.
- *Ola Futurefactory Application:* Used across Line 1 chassis welding, battery marriage, and automated paint shops.

### Takt Time vs. Cycle Time
$$\text{Takt Time} = \frac{\text{Net Available Production Time per Day}}{\text{Customer Demand per Day}}$$
- *Line Balancing Rule:* For stability without starvation or buffering, $\text{Workstation Cycle Time} \le \text{Takt Time}$.
- *Example:* 16 operating hours (57,600 sec) with 1,200 units/day demand $\implies \text{Takt} = \frac{57,600}{1,200} = \mathbf{48\text{ seconds/unit}}$.

### Little's Law (WIP & Lead Time Dynamics)
$$L = \lambda \times W$$
- $L$ = Average Work-in-Progress (WIP) units in the system.
- $\lambda$ = Average arrival rate / throughput (units per unit time).
- $W$ = Average manufacturing lead time / cycle time through the system.
- *Application:* If the paint shop has an arrival throughput $\lambda = 60\text{ frames/hour}$ and paint curing takes $W = 2.5\text{ hours}$, then minimum structural WIP is $L = 60 \times 2.5 = \mathbf{150\text{ frames}}$.

### Multi-Server Queuing Theory ($M/M/c$ Model)
$$\rho = \frac{\lambda}{c \cdot \mu}$$
- $\lambda$ = Customer / vehicle arrival rate (e.g., arrivals per hour).
- $c$ = Number of parallel servers / service bays.
- $\mu$ = Service rate per bay (units serviced per bay per hour).
- $\rho$ = Facility traffic intensity / utilization.
- **Critical Boundary Condition:** $\mathbf{\rho < 1.0}$. If $\rho \ge 1.0$, the queue grows infinitely without bound.
- *Average Time in System ($W$):* $W = W_q + \frac{1}{\mu}$, where $W_q$ is average waiting time in queue.

---

## 2. Supply Chain & Working Capital Metrics

### Cash Conversion Cycle (CCC)
$$\text{CCC} = \text{DIO} + \text{DSO} - \text{DPO}$$
- **Days of Inventory Outstanding (DIO):** $\frac{\text{Average Inventory}}{\text{Cost of Goods Sold (COGS)}} \times 365$
- **Days Sales Outstanding (DSO):** $\frac{\text{Accounts Receivable}}{\text{Total Gross Revenue}} \times 365$
- **Days Payable Outstanding (DPO):** $\frac{\text{Accounts Payable}}{\text{Cost of Goods Sold (COGS)}} \times 365$
- *Founder's Office Target:* Drive negative or near-zero CCC by maintaining D2C upfront payments (low DSO: ~5 days), lean JIT inventory (DIO: ~35 days), and strong supplier credit terms (DPO: ~60 days) $\implies \text{CCC} = 35 + 5 - 60 = \mathbf{-20\text{ days}}$.

### Economic Order Quantity (EOQ) & Safety Stock
$$\text{EOQ} = \sqrt{\frac{2 D S}{H}}$$
- $D$ = Annual demand (units/year).
- $S$ = Ordering / setup cost per shipment (Rs.).
- $H$ = Annual inventory holding cost per unit ($H = i \times C$, where $i$ is capital holding rate and $C$ is unit purchase cost).
- **Dynamic Safety Stock ($SS$):**
  $$SS = Z_{\alpha} \times \sqrt{L \cdot \sigma_D^2 + D^2 \cdot \sigma_L^2}$$
  - $Z_{\alpha}$ = Service level factor ($Z = 2.58$ for 99.5% service level).
  - $L$ = Average supplier lead time; $\sigma_L$ = Std dev of lead time.
  - $D$ = Average daily demand; $\sigma_D$ = Std dev of daily demand.

---

## 3. Financial Modeling & Unit Economics

### Vehicle Contribution Margin Waterfall
$$\text{Net Realized Price (NRP)} = \text{Ex-Showroom Price} - \text{GST (5\% for EV)} + \text{Subsidy (PM E-DRIVE)}$$
$$\text{Contribution Margin 1 (CM1)} = \text{NRP} - \text{Bill of Materials (BOM Cost)}$$
$$\text{Contribution Margin 2 (CM2)} = \text{CM1} - \text{Direct Labor} - \text{Direct Factory Power & Consumables}$$
$$\text{Contribution Margin 3 (CM3)} = \text{CM2} - \text{Outbound Freight} - \text{Warranty Provision} - \text{Direct Sales Incentive}$$
$$\text{EBITDA} = (\text{CM3} \times \text{Volume}) - \text{Fixed SG\&A} - \text{Corporate R\&D Overhead}$$

### Break-Even Volume Analysis
$$Q_{\text{BE}} = \frac{\text{Total Fixed Operating Costs}}{\text{Selling Price per Unit} - \text{Variable Cost per Unit}} = \frac{\text{Fixed Opex}}{\text{Unit CM}}$$
- *Margin of Safety (%):* $\frac{\text{Current Volume} - Q_{\text{BE}}}{\text{Current Volume}} \times 100$

### Customer Lifetime Value (LTV) vs. Customer Acquisition Cost (CAC)
$$\text{LTV} = \frac{\text{Annual Gross Contribution per Customer}}{\text{Annual Churn Rate} + \text{Discount Rate}} + \text{Net LTV of Software/Care Subscriptions}$$
- **Health Benchmark:** $\frac{\text{LTV}}{\text{CAC}} \ge 3.0$; CAC Payback Period $\le 12\text{ months}$.

---

## 4. EV Battery & Thermodynamic Fundamentals

### Battery Energy & Range Relationships
$$\text{Pack Energy (Wh)} = \text{Nominal Cell Voltage (V)} \times \text{Cell Capacity (Ah)} \times N_{\text{cells}}$$
$$\text{Specific Energy Consumption} = \frac{\text{Battery Pack Capacity (Wh)}}{\text{True Operating Range (km)}} \approx 22 - 28\text{ Wh/km (2W EV)}$$
- *C-Rate:* $I = C_{\text{rate}} \times \text{Rated Ah Capacity}$.
- *Heat Generation Rate ($Q_{\text{gen}}$):*
  $$Q_{\text{gen}} = I^2 R_{\text{int}} + I T \left( \frac{\partial E_{\text{OCV}}}{\partial T} \right)$$
  - $I^2 R_{\text{int}}$ = Irreversible Joule heating.
  - $I T \left( \frac{\partial E_{\text{OCV}}}{\partial T} \right)$ = Entropic reversible heat.

---

## 5. Statistical & Hypothesis Testing Metrics

### Process Capability Indices ($C_p$ and $C_{pk}$)
$$C_p = \frac{\text{USL} - \text{LSL}}{6\sigma}$$
$$C_{pk} = \min\left( \frac{\text{USL} - \mu}{3\sigma}, \frac{\mu - \text{LSL}}{3\sigma} \right)$$
- $C_{pk} < 1.0$: Process produces non-conforming scrap parts.
- $C_{pk} = 1.33$: Standard industrial 4-sigma capability.
- $C_{pk} \ge 1.67$: 5-sigma capability.
- $C_{pk} \ge 2.0$: World-Class Six Sigma ($3.4\text{ DPMO}$).
