# Quantitative Aptitude & Business Analytical Reasoning (30 Solved Problems)

> **Role Track:** Founder's Office - General Management (IIT Kanpur Placement 2026-27 Phase 1)  
> **Coverage:** 30 Solved Quantitative & Operational Analysis Problems with Step-by-Step Mathematical Derivations, Formula Foundations, and CXO Strategic Insights.

---

### Q1: Profit & Transfer Price Markup Optimization
**Problem:** A component manufacturing subsidiary produces an EV battery pack at a direct cost of ?35,000. It marks up the price by 40% when transferring to the vehicle assembly line. If assembly overhead adds ?15,000 and the finished retail vehicle sells for ?95,000 net of taxes, calculate the gross manufacturing profit margin on the finished vehicle.  
**Mathematical Proof:**  
1. Transfer price of pack = ?35,000 * 1.40 = ?49,000.  
2. Total vehicle manufacturing cost = ?49,000 + ?15,000 = ?64,000.  
3. Gross Profit = ?95,000 - ?64,000 = ?31,000.  
4. Gross Margin % = (?31,000 / ?95,000) * 100 = 32.63%.  
**Strategic Insight:** Inter-company transfer pricing determines entity-level corporate tax liabilities and functional unit economics.

---

### Q2: Little's Law Assembly Line Throughput
**Problem:** An assembly line maintains an average of 120 scooters as Work-In-Progress (WIP). The total manufacturing throughput time from the first station to end-of-line rollout is 4 hours. How many scooters does the factory produce per 8-hour shift?  
**Mathematical Proof:**  
1. By Little's Law: $L = \lambda 	imes W \implies 120 = \lambda 	imes 4 \implies \lambda = 30	ext{ units/hour}$.  
2. Output per 8-hour shift = 30 * 8 = 240 scooters.  
**Strategic Insight:** Increasing factory output without expanding physical factory floor space requires reducing lead time $W$.

---

### Q3: Working Capital Cash Conversion Cycle (CCC)
**Problem:** An OEM has Days Inventory Outstanding (DIO) of 28 days, Days Sales Outstanding (DSO) of 4 days, and Days Payables Outstanding (DPO) of 55 days. Calculate the Cash Conversion Cycle (CCC) and interpret the financial result.  
**Mathematical Proof:**  
1. $	ext{CCC} = 	ext{DIO} + 	ext{DSO} - 	ext{DPO} = 28 + 4 - 55 = -23	ext{ days}$.  
2. Interpretation: A negative CCC of -23 days means the company collects cash from consumers 23 days before paying its suppliers, generating a free operating cash float.  
**Strategic Insight:** Working capital efficiency allows hyper-growth without debt financing.

---

### Q4: Discounted Payback Period of Robotic Automation Cell
**Problem:** A robotic automation station costs ?2.40 Crore upfront and saves ?8 Lakhs per month in labor and scrap. At a cost of capital of 12% per annum (1% per month), calculate the non-discounted and discounted payback period.  
**Mathematical Proof:**  
1. Non-discounted payback = 240 / 8 = 30 months (2.5 years).  
2. Discounted cash flow: $240 = 8 	imes [1 - (1.01)^{-n}] / 0.01 \implies 0.30 = 1 - (1.01)^{-n} \implies (1.01)^{-n} = 0.70 \implies n = 35.8 pprox 36	ext{ months}$.  
**Strategic Insight:** Automation investments must account for time-value-of-money and technology obsolescence.

---

### Q5: Battery Cell Yield & Scrappage Compounding
**Problem:** A gigafactory coats 100,000 meters of cathode foil daily. Slitting yield is 94%, electrode winding yield is 96%, and formation cycling yield is 98%. What is the cumulative yield and how many meters of foil are scrapped daily?  
**Mathematical Proof:**  
1. Cumulative yield = 0.94 * 0.96 * 0.98 = 0.884352 = 88.44%.  
2. Scrapped foil = 100,000 * (1 - 0.8844) = 11,565 meters/day.  
**Strategic Insight:** Multi-stage yields compound multiplicatively; a 1% scrap reduction across 3 stages saves millions.

---

### Q6: Economic Order Quantity (EOQ) & Safety Stock Sizing
**Problem:** Annual demand for BMS circuit boards is 240,000 units. Ordering cost is ?3,000 per purchase order. Holding cost is ?40 per board per year. Lead time is 16 days with daily demand standard deviation of 30 units. Calculate EOQ and safety stock for 99% SLA (Z = 2.33).  
**Mathematical Proof:**  
1. $	ext{EOQ} = \sqrt{
rac{2 	imes 240,000 	imes 3,000}{40}} = \sqrt{36,000,000} = 6,000	ext{ units}$.  
2. Safety Stock = $Z 	imes \sigma_D 	imes \sqrt{L} = 2.33 	imes 30 	imes \sqrt{16} = 2.33 	imes 30 	imes 4 = 279.6 pprox 280	ext{ units}$.  
**Strategic Insight:** Sizing batches to balance carrying costs against ordering transactions minimizes total inventory costs.

---

### Q7: M/M/c Multi-Server Queueing Server Utilization
**Problem:** A service center has 6 bays. Arrival rate is 18 vehicles/day. Service rate is 3.5 vehicles/bay/day. Calculate server utilization $
ho$. Is the system stable?  
**Mathematical Proof:**  
1. $
ho = 
rac{\lambda}{c 	imes \mu} = 
rac{18}{6 	imes 3.5} = 
rac{18}{21} = 0.8571 = 85.71\%$.  
2. Since $
ho < 1.0$, the queue is stable, but high utilization above 85% causes peak queue buildup.  
**Strategic Insight:** High service utilization creates customer wait time non-linearities; keeping $
ho \le 75\%$ maintains healthy turnaround.

---

### Q8: Customer Acquisition Cost (CAC) and LTV/CAC Ratio
**Problem:** A regional marketing campaign spent ?4.20 Crore and generated 6,000 vehicle deliveries. If each customer generates ?18,000 in gross margin over their vehicle ownership lifecycle, calculate CAC and the LTV/CAC ratio.  
**Mathematical Proof:**  
1. $	ext{CAC} = 
rac{	ext{?4,20,00,000}}{6,000} = 	ext{?7,000}$.  
2. $	ext{LTV} = 	ext{?18,000}$.  
3. $	ext{LTV/CAC} = 
rac{18,000}{7,000} = 2.57	ext{x}$.  
**Strategic Insight:** An LTV/CAC below 3.0x indicates customer acquisition spend must be optimized or post-sale monetization increased.

---

### Q9: Operating Takt Time Calculation
**Problem:** Planned production shift duration is 480 minutes. Scheduled maintenance, tea breaks, and line changeovers take 30 minutes. Customer demand is 450 units per shift. Calculate operating takt time in seconds.  
**Mathematical Proof:**  
1. Net operating time = 480 - 30 = 450 minutes = 27,000 seconds.  
2. $	ext{Takt Time} = 
rac{27,000	ext{ seconds}}{450	ext{ units}} = 60.0	ext{ seconds/unit}$.  
**Strategic Insight:** Takt time sets the heartbeat of the factory; every station must complete its cycle in $\le 60$ seconds.

---

### Q10: Operational Break-Even Volume
**Problem:** A modular battery swap station business incurs fixed costs of ?18 Crore annually. Retail revenue per swap is ?120, and electricity plus station variable cost per swap is ?45. Calculate the annual break-even swap volume.  
**Mathematical Proof:**  
1. Contribution margin per swap = ?120 - ?45 = ?75.  
2. Break-Even Volume = $
rac{	ext{?18,00,00,000}}{75} = 2,400,000	ext{ swaps/year}$ (6,575 swaps/day).  
**Strategic Insight:** Fixed-asset infrastructure investments require massive utilization density to surpass operational break-even.

---

### Q11: Price Elasticity of Demand & Revenue Optimization
**Problem:** An entry-level scooter priced at ?85,000 sells 12,000 units monthly. When the price is reduced to ?79,000, monthly demand expands to 15,000 units. Calculate the price elasticity of demand ($E_d$) and determine whether the price reduction expanded top-line revenue.  
**Mathematical Proof:**  
1. $\% \Delta Q = 
rac{15,000 - 12,000}{12,000} = +25.0\%$.  
2. $\% \Delta P = 
rac{79,000 - 85,000}{85,000} = -7.06\%$.  
3. $E_d = 
rac{+25.0\%}{-7.06\%} = -3.54$ (Highly Elastic!).  
4. Old Revenue = $12,000 	imes 85,000 = 	ext{?102.0 Crore}$.  
5. New Revenue = $15,000 	imes 79,000 = 	ext{?118.5 Crore}$ (Revenue grew by +?16.5 Crore!).  
**Strategic Insight:** In mass 2W markets, price elasticity is highly elastic ($|E_d| > 3.0$); small price reductions unlock massive volume and gross revenue gains.

---

### Q12: Depreciation Tax Shield Valuation
**Problem:** Ola invests ?50 Crore in high-precision automated stamping dies. The asset is depreciated under MACRS/written-down-value at 25% per annum. At a corporate tax rate of 25%, calculate the first-year tax shield cash saving.  
**Mathematical Proof:**  
1. Year 1 Depreciation = ?50 Crore * 25% = ?12.50 Crore.  
2. Depreciation Tax Shield = Depreciation * Tax Rate = ?12.50 Cr * 25% = ?3.125 Crore.  
**Strategic Insight:** Depreciation is a non-cash expense that directly shields taxable income, improving net operating cash flow.

---

### Q13: Internal Rate of Return (IRR) Interpolation
**Problem:** A solar rooftop installation at Futurefactory requires ?10 Crore upfront investment and yields net annual savings of ?3.2 Crore for 4 consecutive years. Estimate the project IRR.  
**Mathematical Proof:**  
1. Cumulative cash flow = $4 	imes 3.2 = 12.8	ext{ Cr}$.  
2. At r = 10%: $NPV = 3.2 	imes 3.1699 - 10 = 10.14 - 10 = +0.14	ext{ Cr}$.  
3. At r = 12%: $NPV = 3.2 	imes 3.0373 - 10 = 9.72 - 10 = -0.28	ext{ Cr}$.  
4. Linear interpolation: $	ext{IRR} pprox 10\% + 
rac{0.14}{0.14 - (-0.28)} 	imes (12\% - 10\%) = 10\% + 
rac{0.14}{0.42} 	imes 2\% = 10\% + 0.67\% = 10.67\%$.  
**Strategic Insight:** Projects with IRR exceeding the corporate cost of capital (typically 9.5%) create net shareholder value.

---

### Q14: Poisson Probability of Service Breakdown Spikes
**Problem:** A service center experiences an average breakdown arrival of $\lambda = 2$ severe battery faults per day. Assuming Poisson arrivals, calculate the probability of experiencing exactly 0 faults and more than 3 faults on a given day.  
**Mathematical Proof:**  
1. Poisson formula: $P(X = k) = 
rac{e^{-\lambda} \lambda^k}{k!}$.  
2. $P(X = 0) = 
rac{e^{-2} 	imes 2^0}{0!} = e^{-2} = 0.1353	ext{ (13.53\%)}$.  
3. $P(X \le 3) = P(0) + P(1) + P(2) + P(3) = 0.1353 + (0.1353 	imes 2) + \left(0.1353 	imes 
rac{4}{2}
ight) + \left(0.1353 	imes 
rac{8}{6}
ight) = 0.1353 	imes (1 + 2 + 2 + 1.333) = 0.1353 	imes 6.333 = 0.857$.  
4. $P(X > 3) = 1 - 0.857 = 0.143	ext{ (14.3\%)}$.  
**Strategic Insight:** Even with an average of 2 faults/day, there is a 14.3% probability of experiencing 4 or more severe failures, requiring dynamic surge capacity.

---

### Q15: Binomial Quality Control Lot Acceptance Sampling
**Problem:** A batch of 5,000 lithium cell tabs is sampled. 50 tabs are randomly inspected. If the underlying manufacturing defect rate is 2.0%, calculate the probability of finding zero defectives in the sample.  
**Mathematical Proof:**  
1. Binomial formula: $P(X = 0) = (1 - p)^n = (1 - 0.02)^{50} = (0.98)^{50}$.  
2. Using logarithm: $\ln(P) = 50 	imes \ln(0.98) = 50 	imes (-0.02020) = -1.010$.  
3. $P(X = 0) = e^{-1.010} = 0.3642	ext{ (36.42\%)}$.  
**Strategic Insight:** In a lot with a 2% defect rate, a sample of 50 will show zero defects 36.4% of the time, proving that small samples can easily fail to catch unacceptable lots.

---

### Q16: Inventory Turnover Ratio & Working Capital Velocity
**Problem:** An EV plant has annual Cost of Goods Sold (COGS) of ?2,400 Crore. Its average inventory balance over the year was ?200 Crore. Calculate the Inventory Turnover Ratio (ITR) and the Days of Inventory Outstanding (DIO).  
**Mathematical Proof:**  
1. $	ext{ITR} = 
rac{	ext{COGS}}{	ext{Average Inventory}} = 
rac{2,400}{200} = 12.0	ext{ turns/year}$.  
2. $	ext{DIO} = 
rac{365}{	ext{ITR}} = 
rac{365}{12} = 30.42	ext{ days}$.  
**Strategic Insight:** Increasing inventory turns from 12 to 18 turns slashes DIO from 30.4 days to 20.3 days, freeing up ?67 Crore in liquid working capital.

---

### Q17: Single-Minute Exchange of Die (SMED) Line Throughput Gain
**Problem:** An automated stamping press has an available shift time of 480 minutes. The press produces 1 stamped chassis every 45 seconds (80 units/hour). Currently, mold changeover occurs twice per shift and takes 60 minutes each time. If SMED reduces each changeover to 15 minutes, how many additional chassis are produced per shift?  
**Mathematical Proof:**  
1. Current changeover downtime = $2 	imes 60 = 120	ext{ minutes}$. Current operating time = 480 - 120 = 360 minutes = 6.0 hours.  
2. Current output = $6.0 	imes 80 = 480	ext{ units/shift}$.  
3. New changeover downtime = $2 	imes 15 = 30	ext{ minutes}$. New operating time = 480 - 30 = 450 minutes = 7.5 hours.  
4. New output = $7.5 	imes 80 = 600	ext{ units/shift}$.  
5. Incremental output = 600 - 480 = +120 units per shift (+25.0% output uplift!).  
**Strategic Insight:** Reducing setup time directly converts idle downtime into revenue-generating production capacity.

---

### Q18: Statistical Process Control (SPC) Cp vs Cpk Shift
**Problem:** A robotic glue dispensing bead width has specifications USL = 6.5 mm, LSL = 4.5 mm. The process standard deviation is $\sigma = 0.25	ext{ mm}$. If the process mean shifts from the target 5.5 mm to 5.8 mm, calculate the new $C_p$ and $C_{pk}$.  
**Mathematical Proof:**  
1. $C_p = 
rac{	ext{USL} - 	ext{LSL}}{6\sigma} = 
rac{6.5 - 4.5}{6 	imes 0.25} = 
rac{2.0}{1.50} = 1.333$.  
2. $C_{pk} = \min\left( 
rac{	ext{USL} - \mu}{3\sigma}, 
rac{\mu - 	ext{LSL}}{3\sigma} 
ight) = \min\left( 
rac{6.5 - 5.8}{0.75}, 
rac{5.8 - 4.5}{0.75} 
ight) = \min\left( 
rac{0.7}{0.75}, 
rac{1.3}{0.75} 
ight) = \min(0.933, 1.733) = 0.933$.  
**Strategic Insight:** $C_p$ measures process spread potential, while $C_{pk}$ measures real-world centering. A mean shift of just 0.3 mm degraded $C_{pk}$ from 1.33 (capable) to 0.93 (producing out-of-spec defects).

---

### Q19: Overall Equipment Effectiveness (OEE) Metric Waterfall
**Problem:** A CNC machining center runs for a planned 16 hours daily. Unplanned downtime is 2 hours. Nominal cycle time is 4.0 minutes per part. During the 14 operating hours, 180 parts are machined. Quality inspection passes 171 parts. Calculate OEE.  
**Mathematical Proof:**  
1. Availability = (16 - 2) / 16 = 14 / 16 = 0.875 (87.5%).  
2. Operating minutes = $14 	imes 60 = 840	ext{ minutes}$. Ideal time for 180 parts = $180 	imes 4.0 = 720	ext{ minutes}$.  
3. Performance = 720 / 840 = 0.8571 (85.71%).  
4. Quality = 171 / 180 = 0.950 (95.0%).  
5. $	ext{OEE} = 0.875 	imes 0.8571 	imes 0.950 = 0.7125 = 71.25\%$.  
**Strategic Insight:** OEE deconstructs factory waste into availability, speed, and quality loss categories.

---

### Q20: Free Cash Flow to Firm (FCFF) Modeling
**Problem:** Ola Electric generates ?350 Crore in EBIT. The effective tax rate is 25%. Depreciation and amortization is ?120 Crore. Capital expenditures for Gigafactory expansion are ?260 Crore. Net working capital increased by ?45 Crore. Calculate FCFF.  
**Mathematical Proof:**  
1. Formula: $	ext{FCFF} = 	ext{EBIT}(1 - t) + 	ext{D\&A} - 	ext{CapEx} - \Delta 	ext{NWC}$.  
2. $	ext{EBIT}(1 - t) = 350 	imes (1 - 0.25) = 350 	imes 0.75 = 	ext{?262.5 Crore}$.  
3. $	ext{FCFF} = 262.5 + 120 - 260 - 45 = 382.5 - 305 = 	ext{?77.5 Crore}$.  
**Strategic Insight:** Positive FCFF confirms that core operating earnings exceed growth capex and working capital investments.

---

### Q21: Break-Even Mileage for Consumer (EV vs ICE TCO)
**Problem:** An electric scooter costs ?1,20,000 upfront and consumes ?0.25 per km in electricity. A comparable ICE petrol scooter costs ?80,000 upfront and consumes ?2.25 per km in fuel. Neglecting maintenance differences, at what cumulative kilometer mileage does the EV break even with the ICE scooter?  
**Mathematical Proof:**  
1. Upfront price premium for EV = ?1,20,000 - ?80,000 = ?40,000.  
2. Running cost savings per km = ?2.25 - ?0.25 = ?2.00 / km.  
3. Break-Even Mileage = $
rac{	ext{?40,000}}{	ext{?2.00/km}} = 20,000	ext{ kilometers}$.  
4. At an average daily commute of 25 km (750 km/month), the buyer reaches break-even in 26.7 months (2.2 years).  
**Strategic Insight:** Total Cost of Ownership (TCO) parity within 2.5 years is the primary purchase catalyst for commercial gig-workers and daily commuters.

---

### Q22: Battery Enclosure Weight Reduction & Range Sensitivity
**Problem:** An EV scooter chassis weighs 105 kg and has an on-road TrueRange of 140 km. Vehicle dynamics testing establishes that every 10 kg of vehicle weight reduction increases range by 3.5%. If replacing stamped steel with an aluminum die-cast swingarm saves 8 kg, what is the new vehicle range?  
**Mathematical Proof:**  
1. Weight reduction = 8 kg.  
2. Range sensitivity = 3.5% per 10 kg = 0.35% per kg.  
3. Total percentage range gain = $8 	imes 0.35\% = +2.80\%$.  
4. New Range = $140 	imes (1 + 0.028) = 140 	imes 1.028 = 143.92	ext{ km}$ (+3.92 km).  
**Strategic Insight:** Lightweight structural design unlocks either extended consumer range or allows downsizing the battery pack to save BOM cost.

---

### Q23: Ride-Hailing Driver Hourly Earnings & Platform Take-Rate
**Problem:** An Ola Cabs driver completes 14 trips in a 10-hour shift. Average trip fare is ?220. Platform commission is 20%. Fuel and maintenance cost is ?55 per trip. Calculate the driver's net hourly earnings.  
**Mathematical Proof:**  
1. Total gross booking fares = $14 	imes 220 = 	ext{?3,080}$.  
2. Platform commission (20%) = ?3,080 * 0.20 = ?616.  
3. Operating expenses = $14 	imes 55 = 	ext{?770}$.  
4. Driver net earnings = ?3,080 - ?616 - ?770 = ?1,694 per shift.  
5. Net hourly wage = 1,694 / 10 = ?169.40 / hour.  
**Strategic Insight:** Maintaining sustainable driver hourly wages prevents driver supply churn and reduces rider cancellation rates.

---

### Q24: Return on Invested Capital (ROIC) vs WACC
**Problem:** An enterprise has Operating NOPAT (Net Operating Profit After Tax) of ?450 Crore. Total debt is ?1,000 Crore, and total shareholder equity is ?2,000 Crore (Invested Capital = ?3,000 Crore). Cost of debt is 8% (tax rate 25%), cost of equity is 14%, and debt/equity ratio is 1:2. Calculate ROIC, WACC, and the Economic Value Added (EVA).  
**Mathematical Proof:**  
1. $	ext{ROIC} = 
rac{	ext{NOPAT}}{	ext{Invested Capital}} = 
rac{450}{3,000} = 15.0\%$.  
2. After-tax cost of debt = $8\% 	imes (1 - 0.25) = 6.0\%$. Weight of debt = 1,000 / 3,000 = 33.33%. Weight of equity = 2,000 / 3,000 = 66.67%.  
3. $	ext{WACC} = (0.3333 	imes 6.0\%) + (0.6667 	imes 14.0\%) = 2.0\% + 9.33\% = 11.33\%$.  
4. $	ext{ROIC} - 	ext{WACC} = 15.0\% - 11.33\% = +3.67\%$ (Positive Spread!).  
5. $	ext{EVA} = 3,000 	imes 3.67\% = 	ext{?110.1 Crore}$ of economic value created.  
**Strategic Insight:** Value creation occurs only when ROIC exceeds WACC; growth with ROIC < WACC destroys enterprise value.

---

### Q25: Takt Time and Required Line Balancing Efficiency
**Problem:** Demand is 900 units across two 8-hour shifts (57,600 operating seconds). Takt time is 64 seconds. An assembly line is designed with 40 workstations. The sum of station cycle times is 2,360 seconds. Calculate the Line Balancing Efficiency and the Balancing Delay (Smoothness Index).  
**Mathematical Proof:**  
1. Theoretical maximum capacity content = $40	ext{ stations} 	imes 64	ext{ seconds} = 2,560	ext{ seconds}$.  
2. Actual work content = 2,360 seconds. Total idle balance time = 2,560 - 2,360 = 200 seconds.  
3. Line Balance Efficiency = $(2,360 / 2,560) 	imes 100 = 92.19\%$.  
4. Balance Delay % = $100\% - 92.19\% = 7.81\%$.  
**Strategic Insight:** World-class assembly line balancing exceeds 90% efficiency, minimizing station idle waiting waste.

---

### Q26: Warranty Failure Actuarial Provisioning
**Problem:** Ola sells 200,000 vehicles with a 3-year warranty. The annual failure rate is 2% in Year 1, 3% in Year 2, and 4% in Year 3. Average repair cost is ?5,000 per failure. Calculate the total warranty reserve liability.  
**Mathematical Proof:**  
1. Cumulative failure rate across 3 years = 2% + 3% + 4% = 9.0%.  
2. Total expected failure incidents = 200,000 * 0.09 = 18,000 incidents.  
3. Total Warranty Provision = 18,000 * ?5,000 = ?90,00,00,000 = ?90.0 Crore.  
**Strategic Insight:** Under-provisioning warranty liability creates future earnings restatement shocks when vehicles age.

---

### Q27: Solar Self-Generation Payback at Futurefactory
**Problem:** A 10 MW captive solar plant at Futurefactory costs ?42 Crore. It generates 15,000,000 kWh annually. Grid industrial power tariff is ?8.50 per kWh. Solar maintenance is ?40 Lakhs/year. Calculate non-discounted payback.  
**Mathematical Proof:**  
1. Annual gross power savings = 15,000,000 * ?8.50 = ?12,75,00,000 (?12.75 Cr).  
2. Net annual savings = ?12.75 Cr - ?0.40 Cr = ?12.35 Crore.  
3. Payback Period = 42 / 12.35 = 3.40 years (40.8 months).  
**Strategic Insight:** Captive renewable energy de-risks plant operating expenses against volatile state industrial grid tariffs.

---

### Q28: Experience Centre Conversion Funnel Sensitivity
**Problem:** A retail funnel processes 10,000 walk-ins. Test ride rate is 50% (5,000), booking rate is 30% (1,500), financing approval is 60% (900), and delivery is 90% (810). If an automated instant-financing tool lifts approval from 60% to 75%, how many incremental deliveries are generated?  
**Mathematical Proof:**  
1. Baseline deliveries = 810.  
2. New financing approvals = 1,500 * 0.75 = 1,125.  
3. New deliveries = 1,125 * 0.90 = 1,012.5 ˜ 1,013 deliveries.  
4. Incremental deliveries = 1,013 - 810 = +203 deliveries (+25.0% increase!).  
**Strategic Insight:** De-bottlenecking the single weakest conversion gate (financing) yields disproportionate top-line delivery growth.

---

### Q29: Battery Cell C-Rate and Thermal Dissipation
**Problem:** A 4.0 kWh battery pack operates at a nominal voltage of 48V (Capacity = 83.33 Ah). During aggressive sport mode acceleration, the battery discharges at a 3C rate for 2 minutes. Internal pack resistance is 25 milliohms (0.025 ohms). Calculate the discharge current and total Joule heat energy dissipated.  
**Mathematical Proof:**  
1. Discharge current $I = 3 	imes 83.33	ext{ Ah} = 250	ext{ Amperes}$.  
2. Joule heating power $P = I^2 	imes R = (250)^2 	imes 0.025 = 62,500 	imes 0.025 = 1,562.5	ext{ Watts (1.56 kW)}$.  
3. Total heat energy in 2 minutes (120 seconds) = $1,562.5 	imes 120 = 187,500	ext{ Joules = 187.5 kJ}$.  
**Strategic Insight:** Liquid cooling channels and thermal interface materials (TIM) must be sized to reject 1.56 kW of heat during high C-rate bursts to prevent cell overheating past 55°C.

---

### Q30: Enterprise Valuation via Discounted Cash Flow (DCF)
**Problem:** An EV business unit is projected to generate ?200 Crore of FCFF next year, growing at 15% per annum for the subsequent 4 years (5-year forecast period). Beyond Year 5, stable terminal growth is 5.0% per annum. If WACC is 11.0%, calculate the enterprise value.  
**Mathematical Proof:**  
1. FCFF Forecast:
   - Year 1: ?200.0 Cr | PV @ 11%: 200 / 1.11 = ?180.18 Cr
   - Year 2: ?230.0 Cr | PV: 230 / (1.11)^2 = ?186.67 Cr
   - Year 3: ?264.5 Cr | PV: 264.5 / (1.11)^3 = ?193.39 Cr
   - Year 4: ?304.18 Cr | PV: 304.18 / (1.11)^4 = ?200.35 Cr
   - Year 5: ?349.80 Cr | PV: 349.80 / (1.11)^5 = ?207.56 Cr
   - Sum of PV of 5-year Cash Flows = ?968.15 Crore.
2. Terminal Value (TV) at Year 5:
   $$	ext{TV}_5 = 
rac{	ext{FCFF}_5 	imes (1 + g)}{	ext{WACC} - g} = 
rac{349.80 	imes 1.05}{0.11 - 0.05} = 
rac{367.29}{0.06} = 	ext{?6,121.50 Crore}.$$
3. PV of Terminal Value = 6,121.50 / (1.11)^5 = 6,121.50 / 1.68506 = ?3,632.81 Crore.
4. Total Enterprise Value (EV) = 968.15 + 3,632.81 = ?4,600.96 Crore.  
**Strategic Insight:** Terminal value typically represents 75-80% of total enterprise value in high-growth industrial deep-tech firms.
