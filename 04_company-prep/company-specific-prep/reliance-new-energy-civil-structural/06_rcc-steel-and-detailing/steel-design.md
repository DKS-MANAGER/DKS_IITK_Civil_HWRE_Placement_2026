# Structural Steel Detailing, Stub Cleats & Galvanization

> **Scope:** Design of tower stub angle connections, stub cleat shear anchors, bolt detailing, and hot-dip galvanization standards per IS 802 and IS 4759 `[STANDARD]`.

---

## 1. Tower Stub Angle & Stub Cleat Anchors

The **Stub Angle** is the lowest structural steel angle that embeds into the reinforced concrete foundation chimney, anchoring the entire tower superstructure into the ground:

```
                            STUB ANGLE & CLEATS IN CHIMNEY
                                          │
                                 Tower Leg Angle
                                        ▲
                                        │ Bolted Splice Joint
                     Ground Level ──────┼──────
                                        │
                                  ┌─────┴─────┐
                                  │   STUB    │ Concrete Chimney
                                  │   ANGLE   │
                                  ├──[CLEAT]──┤ Stub Cleat 1 (Bearing)
                                  │           │
                                  ├──[CLEAT]──┤ Stub Cleat 2 (Bearing)
                                  │           │
                                  ├──[CLEAT]──┤ Stub Cleat 3 (Bottom)
                                  └───────────┘
```

### Mechanical Force Transfer Mechanism
- The stub angle transfers ultimate uplift ($P_{uplift}$) and compression ($P_{comp}$) into the chimney concrete.
- Plain bond between smooth galvanized steel angle and concrete is negligible ($\tau_{bd} \approx 0$).
- Therefore, **Stub Cleats** (short horizontal angle stubs bolted on both flanges of the embedded stub) act as mechanical bearing shelves transferring the force directly into concrete bearing compression:
  $$P_{cleat} = A_{bearing} \cdot f_{br,conc} = (b_{cleat} \cdot t_{cleat}) \cdot (0.45 f_{ck})$$

---

## 2. Hot-Dip Galvanization Standards (IS 4759 / IS 2629)

All transmission tower steel members, plates, and bolts must be hot-dip galvanized to prevent atmospheric corrosion over a 50-year design life:
- **Minimum Zinc Coating Mass:** $\ge 610\text{ g/m}^2$ (equivalent to minimum coating thickness $\ge 86\ \mu\text{m}$).
- **Severe Coastal Exposure (Jamnagar / Marine zone):** Minimum coating thickness specified as **$100\ \mu\text{m} - 120\ \mu\text{m}$**.
- **Quality Control Tests:**
  - *Preece Test (IS 2633):* Measures uniformity of coating by copper sulfate dipping.
  - *Adhesion Test (IS 6159):* Pivoted hammer test to ensure zinc coating does not flake off.
  - *Magnetic Gauge Measurement (IS 3203):* Non-destructive coating thickness testing.
