# Project Monitoring & Controls KPI Analyzer
# Practical Exercise 5: Automated EVM, Variance & Bottleneck Analytics

import csv, os

csv_file = os.path.join(os.path.dirname(__file__), "monitoring_dataset.csv")

total_planned_cost = 0.0
total_actual_cost = 0.0
activities = []
material_shortages = []
delayed_activities = []

with open(csv_file, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        p_cost = float(row["Planned_Cost_INR"])
        a_cost = float(row["Actual_Cost_INR"])
        p_qty = float(row["Planned_Qty"]) if row["Planned_Qty"] else 1.0
        e_qty = float(row["Executed_Qty"]) if row["Executed_Qty"] else 0.0
        
        # EV = Planned Cost * (Executed Qty / Planned Qty)
        pct_exec = min(1.0, e_qty / p_qty) if p_qty > 0 else 0.0
        ev = p_cost * pct_exec
        
        total_planned_cost += p_cost
        total_actual_cost += a_cost
        
        row["EV"] = ev
        row["pct_exec"] = pct_exec * 100.0
        activities.append(row)
        
        # Material check
        if row["Material_Req_MT"] and row["Material_Avail_MT"]:
            req = float(row["Material_Req_MT"])
            avail = float(row["Material_Avail_MT"])
            if avail < req:
                material_shortages.append((row["Activity_ID"], row["Activity_Description"], req - avail))
        
        # Delay check
        if row["Quality_Status"] == "In-Progress" and row["Issue_Description"] != "None":
            delayed_activities.append((row["Activity_ID"], row["Activity_Description"], row["Issue_Description"], row["Responsible_Person"]))

total_ev = sum(a["EV"] for a in activities)
sv = total_ev - total_planned_cost
cv = total_ev - total_actual_cost
spi = total_ev / total_planned_cost if total_planned_cost > 0 else 1.0
cpi = total_ev / total_actual_cost if total_actual_cost > 0 else 1.0

print("="*85)
print("GODREJ PROPERTIES OPERATIONS: EXECUTIVE PROJECT CONTROLS & KPI REPORT")
print("="*85)
print(f"Total Portfolio Budget (Planned Value PV):        INR {total_planned_cost:,.2f}")
print(f"Earned Value (Physical Work Executed EV):         INR {total_ev:,.2f}")
print(f"Actual Expenditure Incurred (Actual Cost AC):    INR {total_actual_cost:,.2f}")
print("-" * 85)
print(f"Schedule Variance (SV = EV - PV):                INR {sv:,.2f}  ({(sv/total_planned_cost)*100:.2f}%)")
print(f"Cost Variance (CV = EV - AC):                    INR {cv:,.2f}  ({(cv/total_actual_cost)*100:.2f}%)")
print(f"Schedule Performance Index (SPI = EV/PV):        {spi:.3f}  ({'AHEAD/ON-TRACK' if spi >= 1.0 else 'BEHIND SCHEDULE'})")
print(f"Cost Performance Index (CPI = EV/AC):            {cpi:.3f}  ({'UNDER BUDGET' if cpi >= 1.0 else 'COST OVERRUN'})")
print("="*85)

print(f"\nCRITICAL MATERIAL BOTTLENECK ALERT ({len(material_shortages)} ACTIVE ITEMS):")
for act_id, desc, gap in material_shortages:
    print(f"  [SHORTAGE] {act_id}: {desc} -> Deficit: {gap:.1f} MT! Escalated to Central Procurement.")

print(f"\nACTIVE SCHEDULE BOTTLENECKS & RESPONSIBLE OWNERS ({len(delayed_activities)} ITEMS):")
for act_id, desc, issue, resp in delayed_activities:
    print(f"  [BOTTLENECK] {act_id} ({desc}): {issue} | Owner: {resp}")
print("="*85)
