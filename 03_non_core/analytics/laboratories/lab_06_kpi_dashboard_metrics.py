"""
Laboratory 06: Enterprise Business KPI & Unit Economics Calculation Engine
Role Focus: Business Analyst / Financial Analytics
Objective: Computation and reconciliation of core commercial unit economics.
Covers: MRR, ARR, Net Revenue Retention (NRR), Gross Revenue Retention (GRR),
Customer Lifetime Value (LTV), Customer Acquisition Cost (CAC), Payback Period, and Contribution Margins (CM1, CM2, CM3).
"""

import pandas as pd
import numpy as np

def run_lab():
    # Synthetic SaaS Cohort Data
    customers_month_0 = 1000
    monthly_arpu = 120.0 # $120 / month
    initial_mrr = customers_month_0 * monthly_arpu # $120,000

    # Year 1 Performance:
    churned_customers = 120
    retained_customers = customers_month_0 - churned_customers # 880
    expansion_mrr = 24000.0 # From retained accounts upgrading
    contraction_mrr = 6000.0 # Downgrades
    churned_mrr = churned_customers * monthly_arpu # $14,400

    ending_mrr = initial_mrr - churned_mrr - contraction_mrr + expansion_mrr

    # Retention Metrics
    grr = (initial_mrr - churned_mrr - contraction_mrr) / initial_mrr * 100
    nrr = ending_mrr / initial_mrr * 100

    # Unit Economics
    annual_churn_rate = churned_customers / customers_month_0
    monthly_churn_rate = 1 - (1 - annual_churn_rate)**(1/12)
    gross_margin_pct = 0.78 # 78% software gross margin

    # Customer Lifetime Value (LTV)
    ltv = (monthly_arpu * gross_margin_pct) / monthly_churn_rate

    # Acquisition Costs
    total_sales_marketing_spend = 250000.0 # $250k
    new_customers_acquired = 500
    cac = total_sales_marketing_spend / new_customers_acquired # $500

    ltv_to_cac_ratio = ltv / cac
    cac_payback_months = cac / (monthly_arpu * gross_margin_pct)

    print("=== SAAS UNIT ECONOMICS SCORECARD ===")
    print(f"Beginning MRR:              ${initial_mrr:,.2f}")
    print(f"Ending MRR:                 ${ending_mrr:,.2f}")
    print(f"Gross Revenue Retention:    {grr:.2f}% (Benchmark: >85%)")
    print(f"Net Revenue Retention:      {nrr:.2f}% (Benchmark: >110%)")
    print(f"Customer Acquisition Cost:  ${cac:,.2f}")
    print(f"Customer Lifetime Value:    ${ltv:,.2f}")
    print(f"LTV / CAC Ratio:            {ltv_to_cac_ratio:.2f}x (Target: 3.0x - 5.0x)")
    print(f"CAC Payback Period:         {cac_payback_months:.1f} months (Target: <12 months)")

    # E-Commerce Marketplace Contribution Margin Decomposition
    gmv = 1000000.0 # $1M
    take_rate = 0.14 # 14%
    gross_revenue = gmv * take_rate # $140,000

    pg_fees = 0.015 * gmv # 1.5% payment gateway fee = $15,000
    cm1 = gross_revenue - pg_fees
    cm1_margin = cm1 / gross_revenue * 100

    fulfillment_costs = 35000.0 # Shipping & warehousing
    rto_return_freight = 12000.0 # Reverse logistics
    cm2 = cm1 - fulfillment_costs - rto_return_freight
    cm2_margin = cm2 / gross_revenue * 100

    performance_marketing = 45000.0 # Google & Meta ads
    cm3 = cm2 - performance_marketing
    cm3_margin = cm3 / gross_revenue * 100

    print("\n=== MARKETPLACE CONTRIBUTION MARGIN BREAKDOWN ===")
    print(f"Gross Merchandise Value:   ${gmv:,.2f}")
    print(f"Gross Revenue (14% Take):  ${gross_revenue:,.2f}")
    print(f"Contribution Margin 1:     ${cm1:,.2f} ({cm1_margin:.1f}%)")
    print(f"Contribution Margin 2:     ${cm2:,.2f} ({cm2_margin:.1f}%)")
    print(f"Contribution Margin 3:     ${cm3:,.2f} ({cm3_margin:.1f}%)")

    assert ltv_to_cac_ratio > 3.0, "LTV/CAC ratio fails economic viability!"
    assert cm3 > 0, "CM3 must be profitable!"
    print("\n[SUCCESS] Laboratory 06 executed cleanly with full economic assertions verified.")

if __name__ == '__main__':
    run_lab()
