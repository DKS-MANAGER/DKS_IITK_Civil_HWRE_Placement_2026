# Critical Path Method (CPM) & Float Analysis
## Network Scheduling, Time-Cost Trade-Offs & Schedule Compression

> **Core Disciplines:** CPM Forward/Backward Pass, Float Classification, Crashing vs. Fast-Tracking.

---

## 1. Network Logic & Calculations

```
        +---------------------------------------------------------+
        |  ES (Early Start)             EF (Early Finish = ES + t)|
        |              [ ACTIVITY NAME & DURATION ]               |
        |  LS (Late Start = LF - t)     LF (Late Finish)          |
        +---------------------------------------------------------+
```

1. **Forward Pass (Early Dates & Total Project Duration):**
   - $\text{ES}_{\text{start}} = 0$
   - $\text{EF} = \text{ES} + \text{Duration}$
   - $\text{ES}_{\text{successor}} = \max(\text{EF}_{\text{all predecessors}})$
2. **Backward Pass (Late Dates):**
   - $\text{LF}_{\text{end}} = \text{EF}_{\text{end}}$
   - $\text{LS} = \text{LF} - \text{Duration}$
   - $\text{LF}_{\text{predecessor}} = \min(\text{LS}_{\text{all successors}})$
3. **Float Derivations:**
   - **Total Float (TF):** Maximum delay an activity can suffer without delaying project completion:
     $$\text{TF} = \text{LS} - \text{ES} = \text{LF} - \text{EF}$$
   - **Free Float (FF):** Delay an activity can suffer without delaying the early start of any immediate successor:
     $$\text{FF} = \min(\text{ES}_{\text{successors}}) - \text{EF}$$
   - **Independent Float (IF):** Delay possible under worst-case predecessor/successor scheduling:
     $$\text{IF} = \max(0, \min(\text{ES}_{\text{succ}}) - \max(\text{LF}_{\text{pred}}) - t)$$
4. **Critical Path Identification:** Sequence of connected activities where **$\text{Total Float} = 0$**. Any slip on the critical path directly delays the project completion date.

---

## 2. Schedule Compression Techniques: Crashing vs. Fast-Tracking

| Strategy | Operational Definition | Practical Site Application | Associated Risks & Trade-Offs |
|---|---|---|---|
| **Crashing** | Adding resources to critical path activities to shorten duration at minimum additional cost. | Mobilizing a second bar-bending gang or deploying an additional concrete pump on pour days. | Increases direct project costs (overtime wages, crane rental fees). |
| **Fast-Tracking** | Performing activities in parallel that were originally planned in series. | Commencing internal AAC masonry on lower floors while upper superstructure RCC casting is still underway. | Increases rework risk; requires strict safety overhead protection nets for lower workers. |
