# G+10 Residential Tower CPM Schedule Calculation
# Practical Exercise 2: Critical Path & Delay Recovery Engine

activities = [
    {"id": "A", "desc": "Site Mobilization & Enabling Works", "dur": 15, "pred": []},
    {"id": "B", "desc": "Excavation & Shoring Contiguous Piles", "dur": 30, "pred": ["A"]},
    {"id": "C", "desc": "PCC Levelling Course & Waterproofing", "dur": 10, "pred": ["B"]},
    {"id": "D", "desc": "Raft Foundation Reinforcement & Pour", "dur": 20, "pred": ["C"]},
    {"id": "E", "desc": "Basement Retaining Walls & Slabs", "dur": 25, "pred": ["D"]},
    {"id": "F", "desc": "Ground Floor Monolithic Superstructure", "dur": 14, "pred": ["E"]},
    {"id": "G", "desc": "Typical Floors 1 to 10 Superstructure (10x8d)", "dur": 80, "pred": ["F"]},
    {"id": "H", "desc": "Terrace Floor & Water Tank Construction", "dur": 15, "pred": ["G"]},
    {"id": "I", "desc": "External Facade & Window Installation", "dur": 45, "pred": ["G"]},
    {"id": "J", "desc": "Internal Masonry, Plaster & Waterproofing", "dur": 60, "pred": ["G"]},
    {"id": "K", "desc": "Internal Tiling, Flooring & Gypsum Punning", "dur": 40, "pred": ["J"]},
    {"id": "L", "desc": "Lift & MEP Testing & Commissioning", "dur": 25, "pred": ["H", "K"]},
    {"id": "M", "desc": "Final Snagging & Customer Handover", "dur": 15, "pred": ["I", "L"]}
]

# Forward Pass
act_dict = {a["id"]: a for a in activities}
for a in activities:
    if not a["pred"]:
        a["es"] = 0
    else:
        a["es"] = max(act_dict[p]["ef"] for p in a["pred"])
    a["ef"] = a["es"] + a["dur"]

project_duration = max(a["ef"] for a in activities)

# Backward Pass
for a in reversed(activities):
    successors = [s for s in activities if a["id"] in s["pred"]]
    if not successors:
        a["lf"] = project_duration
    else:
        a["lf"] = min(s["ls"] for s in successors)
    a["ls"] = a["lf"] - a["dur"]
    a["tf"] = a["ls"] - a["es"]
    a["critical"] = (a["tf"] == 0)

print("="*80)
print(f"G+10 TOWER MASTER CPM SCHEDULE (TOTAL PROJECT DURATION = {project_duration} DAYS)")
print("="*80)
print(f"{'ID':<3} | {'Description':<42} | {'Dur':<4} | {'ES':<4} | {'EF':<4} | {'LS':<4} | {'LF':<4} | {'TF':<3} | {'Status'}")
print("-" * 80)
for a in activities:
    status = "CRITICAL" if a["critical"] else "Float"
    print(f"{a['id']:<3} | {a['desc']:<42} | {a['dur']:<4} | {a['es']:<4} | {a['ef']:<4} | {a['ls']:<4} | {a['lf']:<4} | {a['tf']:<3} | {status}")
print("="*80)
