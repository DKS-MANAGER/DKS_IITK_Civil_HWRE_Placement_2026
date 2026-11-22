# Chassis Fatigue & S-N Durability Simulator
# Evaluates Basquin's HCF, Goodman Mean Stress Correction, and Shot Peening Benefits

import math

def calculate_fatigue_life(sigma_max, sigma_min, sut, se_prime, kt, notch_sensitivity_q, residual_stress=0.0):
    # Alternating and mean stress
    sigma_a_nominal = (sigma_max - sigma_min) / 2.0
    sigma_m_nominal = (sigma_max + sigma_min) / 2.0
    
    # Fatigue notch factor Kf
    kf = 1.0 + notch_sensitivity_q * (kt - 1.0)
    
    # Effective stresses including notch and surface residual stress
    sigma_a_effective = sigma_a_nominal * kf
    sigma_m_effective = (sigma_m_nominal * kf) + residual_stress
    
    # Corrected endurance limit via Goodman
    if sigma_m_effective >= sut:
        return {"status": "FAIL_STATIC", "cycles": 0, "safety_factor": 0.0}
    
    # Se_effective with Goodman correction
    se_effective = se_prime * (1.0 - (max(0.0, sigma_m_effective) / sut))
    safety_factor = se_effective / sigma_a_effective
    
    # Basquin's parameters for A380 cast aluminum: sigma_f_prime ~ 380 MPa, b ~ -0.11
    sigma_f_prime = 380.0
    b = -0.11
    
    # Estimate cycles to failure Nf
    # sigma_a = sigma_f_prime * (2 * Nf)^b  =>  (2 * Nf) = (sigma_a / sigma_f_prime)^(1/b)
    if sigma_a_effective <= se_effective and safety_factor >= 1.0:
        cycles = 1000000.0 # Infinite life regime (>10^6 cycles)
    else:
        try:
            two_nf = (sigma_a_effective / sigma_f_prime) ** (1.0 / b)
            cycles = two_nf / 2.0
        except:
            cycles = 1000000.0
            
    return {
        "sigma_a_effective": round(sigma_a_effective, 2),
        "sigma_m_effective": round(sigma_m_effective, 2),
        "kf_notch_factor": round(kf, 3),
        "safety_factor_goodman": round(safety_factor, 3),
        "predicted_cycles_to_failure": round(cycles, 1)
    }

if __name__ == "__main__":
    print("=== CHASSIS COMPONENT FATIGUE & DURABILITY SIMULATOR ===")
    sut = 330.0 # MPa (Tensile Strength of A380 Aluminum)
    se_prime = 130.0 # MPa (Base endurance limit)
    
    # Baseline: Sharp fillet (R = 1.5mm -> Kt = 2.45), No shot peening
    print("\n--- BASELINE DESIGN (R=1.5mm, Kt=2.45, No Shot Peening) ---")
    base = calculate_fatigue_life(sigma_max=110.0, sigma_min=20.0, sut=sut, se_prime=se_prime, kt=2.45, notch_sensitivity_q=0.85, residual_stress=0.0)
    print("Baseline Fatigue:", base)
    
    # Optimized Design: Large fillet (R = 4.0mm -> Kt = 1.38) + Shot Peening (-250 MPa)
    print("\n--- OPTIMIZED DESIGN (R=4.0mm, Kt=1.38, Shot Peening -250 MPa) ---")
    opt = calculate_fatigue_life(sigma_max=110.0, sigma_min=20.0, sut=sut, se_prime=se_prime, kt=1.38, notch_sensitivity_q=0.85, residual_stress=-250.0)
    print("Optimized Fatigue:", opt)
    print("\n[SUCCESS] Chassis fatigue analysis executed with zero errors.")
