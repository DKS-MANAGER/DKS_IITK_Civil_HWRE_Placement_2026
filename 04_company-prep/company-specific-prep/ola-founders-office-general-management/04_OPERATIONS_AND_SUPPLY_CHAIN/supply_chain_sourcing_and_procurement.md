# Supply Chain Sourcing, Procurement & Inventory Optimization

> **Focus:** 1,200+ Bill of Materials (BOM) components, Import Substitution, and Safety Stock.

---

## 1. Economic Order Quantity (EOQ) & Safety Stock Model

$$\text{EOQ} = \sqrt{\frac{2 \times D \times S}{H}}$$
- $D$ = Annual component demand.
- $S$ = Ordering cost per batch (customs clearance, shipping inspection, logistics setup).
- $H$ = Annual inventory holding cost per unit (warehouse rent, insurance, cost of capital ~18%).

### Safety Stock Sizing for Volatile Lead Times
$$\text{Safety Stock} = Z \times \sqrt{L \times \sigma_D^2 + D^2 \times \sigma_L^2}$$
- $Z$ = Service level factor (1.645 for 95% service level, 2.33 for 99%).
- $L$ = Average supplier lead time; $\sigma_L$ = Standard deviation of lead time.
- $D$ = Average daily demand; $\sigma_D$ = Standard deviation of daily demand.

---

## 2. The 3-Tier Supplier Localization Matrix

| Component Category | Key Items | Sourcing Strategy | Risk Mitigation |
| :--- | :--- | :--- | :--- |
| **Tier 1: Strategic Sovereign** | 4680 Cells, BMS Algorithms, Motor Inverter | 100% In-house Gigafactory & Bengaluru BIC | Cleanroom quality audits, internal cell pilot runs |
| **Tier 2: Specialized Tier-1** | Neodymium Magnets, Automotive Microcontrollers | Strategic Long-Term Agreements (LTAs) | 60-day buffer inventory, secondary qualified source |
| **Tier 3: Localized Fabrication**| Die-cast Aluminum, Stamped Steel, Wire Harness | Clustered supplier park around Krishnagiri | Just-in-Time (JIT) 4-hour replenishment cycles |
