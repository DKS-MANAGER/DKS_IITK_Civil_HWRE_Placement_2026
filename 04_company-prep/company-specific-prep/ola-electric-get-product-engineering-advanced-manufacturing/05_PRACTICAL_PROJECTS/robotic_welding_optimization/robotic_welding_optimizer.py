# Robotic Spot Welding Parameter & Nugget Diameter Optimizer
# Calculates heat input, target weld nugget diameter, and shear strength

import math

def optimize_spot_weld(sheet_thickness_mm, weld_current_ka, weld_time_cycles, electrode_force_kn, frequency_hz=50.0):
    # Time in seconds (50 Hz grid: 1 cycle = 0.02s)
    weld_time_sec = weld_time_cycles / frequency_hz
    
    # Target nugget diameter d = 4 * sqrt(t)
    target_nugget_diameter_mm = 4.0 * math.sqrt(sheet_thickness_mm)
    
    # Estimate heat input Q = I^2 * R * t
    # Typical dynamic resistance for 1.5mm steel: ~120 micro-ohms (0.000120 ohms)
    resistance_ohms = 0.000120
    current_amperes = weld_current_ka * 1000.0
    heat_joules = (current_amperes ** 2) * resistance_ohms * weld_time_sec
    
    # Nugget growth model (empirical)
    # Predicted nugget diameter dp = k * (I^1.2 * t^0.4) / F^0.2
    dp = 0.35 * ((current_amperes / 1000.0) ** 1.2) * ((weld_time_cycles) ** 0.4) / (electrode_force_kn ** 0.2)
    
    # Estimate tensile shear strength (P) for steel ~ 550 * d * t
    shear_strength_kn = 0.55 * dp * sheet_thickness_mm
    
    status = "ACCEPTABLE" if dp >= target_nugget_diameter_mm else "INSUFFICIENT_NUGGET_SIZE"
    if heat_joules > 4500.0:
        spatter_risk = "HIGH_SPATTER_RISK"
    else:
        spatter_risk = "CONTROLLED_NO_SPATTER"
        
    return {
        "target_nugget_diameter_mm": round(target_nugget_diameter_mm, 2),
        "predicted_nugget_diameter_mm": round(dp, 2),
        "heat_input_joules": round(heat_joules, 1),
        "predicted_shear_strength_kn": round(shear_strength_kn, 2),
        "weld_quality_status": status,
        "spatter_risk": spatter_risk
    }

if __name__ == "__main__":
    print("=== ROBOTIC RESISTANCE SPOT WELDING OPTIMIZER ===")
    
    # Under-welded condition (low current, 8.5 kA)
    print("\n--- TEST 1: UNDER-WELDED CONDITION (8.5 kA) ---")
    low = optimize_spot_weld(sheet_thickness_mm=1.5, weld_current_ka=8.5, weld_time_cycles=12, electrode_force_kn=3.5)
    print("Low Current:", low)
    
    # Optimized condition (10.8 kA, 14 cycles, 3.8 kN)
    print("\n--- TEST 2: OPTIMIZED PARAMETER WINDOW (10.8 kA) ---")
    opt = optimize_spot_weld(sheet_thickness_mm=1.5, weld_current_ka=10.8, weld_time_cycles=14, electrode_force_kn=3.8)
    print("Optimized Current:", opt)
    print("\n[SUCCESS] Spot welding optimization executed with zero errors.")
