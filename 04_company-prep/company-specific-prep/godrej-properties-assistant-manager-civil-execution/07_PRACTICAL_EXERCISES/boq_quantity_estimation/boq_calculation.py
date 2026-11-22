# BOQ Take-Off & Rate Analysis for Typical High-Rise Floor
# Practical Exercise 3: Quantity Surveying & Cost Estimation

# Quantities for typical residential floor (400 sq.m slab area)
items = [
    {"desc": "Reinforced Cement Concrete M35 (Columns, Walls, Slabs)", "unit": "cu.m", "qty": 140.0, "rate": 6800.0},
    {"desc": "High Strength TMT Reinforcement Steel Fe 500D", "unit": "MT", "qty": 15.4, "rate": 72000.0},
    {"desc": "Aluminium Formwork (Mivan) Panel Shuttering", "unit": "sq.m", "qty": 920.0, "rate": 450.0},
    {"desc": "AAC Block Masonry (100mm & 150mm thick with adhesive)", "unit": "sq.m", "qty": 380.0, "rate": 950.0},
    {"desc": "Internal 12mm Cement Plaster / Gypsum Punning", "unit": "sq.m", "qty": 760.0, "rate": 220.0},
    {"desc": "Wet Area 2-Coat Polymer Modified Waterproofing", "unit": "sq.m", "qty": 85.0, "rate": 380.0},
    {"desc": "Vitrified Tile Flooring (800x800mm with adhesive)", "unit": "sq.m", "qty": 320.0, "rate": 1150.0}
]

print("="*85)
print("TYPICAL HIGH-RISE FLOOR BILL OF QUANTITIES (BOQ) & DIRECT COST ESTIMATE")
print("="*85)
print(f"{'Item':<3} | {'Description':<50} | {'Qty':<7} | {'Unit':<5} | {'Rate (INR)':<10} | {'Amount (INR)'}")
print("-" * 85)

total_cost = 0.0
for i, it in enumerate(items, 1):
    amt = it["qty"] * it["rate"]
    total_cost += amt
    print(f"{i:<3} | {it['desc']:<50} | {it['qty']:<7.1f} | {it['unit']:<5} | {it['rate']:<10.2f} | {amt:,.2f}")

print("="*85)
print(f"PRIME DIRECT COST PER FLOOR:                                          INR {total_cost:,.2f}")
water_elec = total_cost * 0.015
oh_profit = (total_cost + water_elec) * 0.15
total_with_oh = total_cost + water_elec + oh_profit
print(f"Water & Electricity (1.5%):                                            INR {water_elec:,.2f}")
print(f"Contractor Overheads & Profit (15.0%):                                 INR {oh_profit:,.2f}")
print(f"TOTAL CERTIFIED BILLING VALUE PER FLOOR (EXCL. GST):                   INR {total_with_oh:,.2f}")
print(f"GST @ 18.0%:                                                           INR {total_with_oh * 0.18:,.2f}")
print(f"GROSS CONTRACTOR BILLABLE PER FLOOR:                                   INR {total_with_oh * 1.18:,.2f}")
print("="*85)
