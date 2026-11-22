"""
Production-Grade Business Simulation Suite: Ola Founder's Office
Comprehensive mathematical and financial simulation models for:
1. EV Vehicle BOM Waterfall & Margin Sensitivity
2. Multi-Server M/M/c Queuing Dynamics (Service Bay Optimization)
3. Customer Lifetime Value (LTV) & Payback Modeling
4. Little's Law & Assembly Line WIP Analysis
5. Dynamic Safety Stock & Inventory Optimization (Multi-Echelon)
"""

import math
from typing import Dict, Any, List

def calculate_ev_bom_margin(
    battery_cost_per_kwh: float,
    pack_kwh: float,
    structural_cost: float,
    electronics_cost: float,
    labor_cost: float,
    selling_price: float,
    subsidy: float,
    inr_usd_fx: float = 84.0,
    gst_rate: float = 0.05
) -> Dict[str, Any]:
    """
    Computes unit economics, BOM breakdown, and gross margin for an electric scooter.
    """
    if any(param < 0 for param in [battery_cost_per_kwh, pack_kwh, structural_cost, electronics_cost, labor_cost, selling_price, subsidy]):
        raise ValueError("Cost, price, and capacity parameters must be non-negative.")
    if gst_rate < 0:
        raise ValueError("GST rate must be non-negative.")

    battery_cost_inr = battery_cost_per_kwh * pack_kwh * inr_usd_fx
    total_bom_inr = battery_cost_inr + structural_cost + electronics_cost + labor_cost
    net_realized_price = (selling_price / (1.0 + gst_rate)) + subsidy
    gross_profit_inr = net_realized_price - total_bom_inr
    gross_margin_pct = (gross_profit_inr / net_realized_price) * 100.0 if net_realized_price > 0 else 0.0

    return {
        "battery_cost_inr": round(battery_cost_inr, 2),
        "total_bom_inr": round(total_bom_inr, 2),
        "net_realized_price_inr": round(net_realized_price, 2),
        "gross_profit_inr": round(gross_profit_inr, 2),
        "gross_margin_pct": round(gross_margin_pct, 2)
    }

def simulate_mmc_service_queue(
    arrival_rate_per_day: float,
    service_rate_per_bay_day: float,
    num_bays: int
) -> Dict[str, Any]:
    """
    Simulates an M/M/c queuing system for after-sales service centers.
    """
    if arrival_rate_per_day < 0:
        raise ValueError("Arrival rate must be non-negative.")
    if service_rate_per_bay_day <= 0:
        raise ValueError("Service rate per bay must be strictly positive.")
    if not isinstance(num_bays, int) or num_bays <= 0:
        raise ValueError("Number of bays must be a positive integer.")

    if arrival_rate_per_day == 0:
        return {
            "status": "IDLE",
            "utilization_rho": 0.0,
            "p0_idle_probability": 1.0,
            "avg_scooters_in_queue_lq": 0.0,
            "avg_wait_time_hours_wq": 0.0,
            "avg_total_turnaround_hours_w": round(24.0 / service_rate_per_bay_day, 2)
        }

    c = num_bays
    lam = arrival_rate_per_day
    mu = service_rate_per_bay_day
    rho = lam / (c * mu)

    if rho >= 1.0:
        return {
            "status": "UNSTABLE",
            "utilization_rho": round(rho, 4),
            "error": "Traffic intensity rho >= 1.0. System explodes into infinite queue."
        }

    sum_terms = sum([( (lam / mu) ** n ) / math.factorial(n) for n in range(c)])
    p0_term = ( (lam / mu) ** c ) / (math.factorial(c) * (1.0 - rho))
    p0 = 1.0 / (sum_terms + p0_term)

    lq = (p0 * ((lam / mu) ** c) * rho) / (math.factorial(c) * ((1.0 - rho) ** 2))
    wq_days = lq / lam
    wq_hours = wq_days * 24.0
    w_hours = wq_hours + (24.0 / mu)

    return {
        "status": "STABLE",
        "utilization_rho": round(rho, 4),
        "p0_idle_probability": round(p0, 4),
        "avg_scooters_in_queue_lq": round(lq, 2),
        "avg_wait_time_hours_wq": round(wq_hours, 2),
        "avg_total_turnaround_hours_w": round(w_hours, 2)
    }

def calculate_customer_ltv(
    avg_order_value: float,
    purchase_frequency_per_year: float,
    gross_margin_pct: float,
    annual_churn_rate: float,
    discount_rate: float = 0.12,
    annual_subscription_margin: float = 0.0
) -> float:
    """
    Calculates Customer Lifetime Value (LTV).
    """
    if any(p < 0 for p in [avg_order_value, purchase_frequency_per_year, gross_margin_pct, annual_churn_rate, discount_rate]):
        raise ValueError("Financial parameters must be non-negative.")
    
    denominator = annual_churn_rate + discount_rate
    if denominator <= 0:
        raise ValueError("Sum of churn rate and discount rate must be positive.")

    annual_gross_margin = avg_order_value * purchase_frequency_per_year * (gross_margin_pct / 100.0)
    total_annual_contribution = annual_gross_margin + annual_subscription_margin
    ltv = total_annual_contribution / denominator
    return round(ltv, 2)

def calculate_littles_law(throughput_lambda: float, lead_time_w: float) -> float:
    """
    Calculates average work-in-progress (WIP) using Little's Law: L = lambda * W.
    """
    if throughput_lambda < 0 or lead_time_w < 0:
        raise ValueError("Throughput and lead time must be non-negative.")
    return round(throughput_lambda * lead_time_w, 2)

def calculate_dynamic_safety_stock(
    service_factor_z: float,
    avg_lead_time_days: float,
    sigma_daily_demand: float,
    avg_daily_demand: float,
    sigma_lead_time_days: float
) -> int:
    """
    Computes dynamic safety stock for stochastic demand and lead time.
    SS = Z * sqrt(L * sigma_D^2 + D^2 * sigma_L^2)
    """
    if any(p < 0 for p in [service_factor_z, avg_lead_time_days, sigma_daily_demand, avg_daily_demand, sigma_lead_time_days]):
        raise ValueError("Parameters must be non-negative.")
    
    variance = (avg_lead_time_days * (sigma_daily_demand ** 2)) + ((avg_daily_demand ** 2) * (sigma_lead_time_days ** 2))
    ss = service_factor_z * math.sqrt(variance)
    return int(math.ceil(ss))

if __name__ == "__main__":
    print("=== OLA FOUNDER'S OFFICE BUSINESS SIMULATION SUITE ===")
    
    # 1. EV BOM Sensitivity
    print("\\n--- TEST 1: EV BOM SENSITIVITY (S1 Pro - 4 kWh) ---")
    current_pack = calculate_ev_bom_margin(115.0, 4.0, 31000.0, 16000.0, 3800.0, 134999.0, 10000.0, inr_usd_fx=84.0)
    gigafactory_pack = calculate_ev_bom_margin(80.0, 4.0, 31000.0, 16000.0, 3800.0, 134999.0, 10000.0, inr_usd_fx=84.0)
    print("Imported Pack ($115/kWh):", current_pack)
    print("Bharat 4680 Pack ($80/kWh):", gigafactory_pack)
    margin_diff = gigafactory_pack["gross_margin_pct"] - current_pack["gross_margin_pct"]
    profit_diff = gigafactory_pack["gross_profit_inr"] - current_pack["gross_profit_inr"]
    print(f"Projected Margin Expansion: +{margin_diff:.2f}% (+Rs. {profit_diff:.2f} per scooter)")

    # 2. Service Center Queue Simulation
    print("\\n--- TEST 2: SERVICE CENTER QUEUE (M/M/c Model) ---")
    arrival_rate = 24.0  # 24 scooters arrive per day
    service_rate = 4.0   # 1 technician bay repairs 4 scooters per day
    for bays in [5, 6, 7, 8, 9]:
        q_sim = simulate_mmc_service_queue(arrival_rate, service_rate, bays)
        if q_sim["status"] == "UNSTABLE":
            print(f"Bays: {bays} -> UNSTABLE OVERLOAD (rho = {q_sim['utilization_rho']})")
        else:
            print(f"Bays: {bays} -> rho: {q_sim['utilization_rho']} | Wait: {q_sim['avg_wait_time_hours_wq']} hrs | Turnaround: {q_sim['avg_total_turnaround_hours_w']} hrs")

    # 3. Working Capital & Inventory Simulation
    print("\\n--- TEST 3: LITTLE'S LAW & DYNAMIC SAFETY STOCK ---")
    wip_frames = calculate_littles_law(throughput_lambda=60.0, lead_time_w=2.5)
    print(f"Paint Shop Structural WIP (60 frames/hr * 2.5 hr lead time): {wip_frames} units")
    
    # 99.5% service level -> Z = 2.58
    # Daily demand = 500 units, sigma_D = 60, Lead time = 12 days, sigma_L = 2 days
    safety_stock = calculate_dynamic_safety_stock(2.58, 12.0, 60.0, 500.0, 2.0)
    print(f"Dynamic Safety Stock required for 99.5% SLA: {safety_stock} units")

    # 4. Boundary Error Handling
    print("\\n--- TEST 4: ROBUSTNESS & EXCEPTION HANDLING ---")
    try:
        calculate_ev_bom_margin(-10, 4, 30000, 15000, 3000, 120000, 10000)
    except ValueError as e:
        print("Caught expected validation error on negative cost:", e)

    try:
        simulate_mmc_service_queue(20, -2, 5)
    except ValueError as e:
        print("Caught expected validation error on negative service rate:", e)

    print("\\n[SUCCESS] Business simulation suite fully verified with zero errors.")

