# validate_reliance_depth.py - Deep Mathematical & Structural Validation
import math
import os
import re
import sys

# Support running against target dir or staging
DEFAULT_TARGET_DIR = r"C:\Users\divya\OneDrive\Documents\GitHub\DKS_IITK_Civil_HWRE_Placement_2026\04_company-prep\company-specific-prep\reliance-new-energy-civil-structural"
STAGING_DIR = r"C:\Users\divya\DKS_Reliance_Staging\reliance-new-energy-civil-structural"

if os.path.exists(DEFAULT_TARGET_DIR):
    TARGET_DIR = DEFAULT_TARGET_DIR
else:
    TARGET_DIR = STAGING_DIR

print("=" * 70)
print("RUNNING DEEP MATHEMATICAL & TECHNICAL AUDIT")
print(f"Target Directory: {TARGET_DIR}")
print("=" * 70)

errors = []

# -------------------------------------------------------------
# 1. Catenary vs Parabolic Math Verification
# -------------------------------------------------------------
print("\n[CHECK 1] Catenary Mechanics & Truncation Math Verification...")
w = 21.40  # N/m (ACSR Bersimis)
T0 = 39160.0  # N
L = 900.0  # m
c = T0 / w  # 1829.9065 m

u = L / (2 * c)
s_cat = c * (math.cosh(u) - 1.0)
s_par = (w * L**2) / (8 * T0)
trunc_err = (s_cat - s_par) / s_cat * 100

print(f"  - Catenary parameter c = {c:.2f} m")
print(f"  - Exact Catenary Sag = {s_cat:.3f} m")
print(f"  - Parabolic Sag      = {s_par:.3f} m")
print(f"  - Truncation Error   = {trunc_err:.3f}%")

if abs(s_cat - 55.610) > 0.05:
    errors.append(f"Catenary sag mismatch: expected 55.61m, got {s_cat:.3f}m")
if abs(trunc_err - 0.502) > 0.05:
    errors.append(f"Truncation error mismatch: expected 0.502%, got {trunc_err:.3f}%")

# -------------------------------------------------------------
# 2. State Change Cubic Equation Verification
# -------------------------------------------------------------
print("\n[CHECK 2] Cubic Change of State Newton-Raphson Solver Verification...")
AE = 40995990.0
alpha = 19.3e-6
w1 = 19.64
w2 = 19.64
L_span = 400.0
T1 = 35464.0
dt = 85.0 - 32.0

term_geom = (L_span**2 * AE) / 24.0
term_init = (w1**2 / T1**2) * term_geom
term_thermal = alpha * dt * AE

K1 = term_init + term_thermal - T1
K2 = (w2**2) * term_geom

T2 = 25000.0
for _ in range(20):
    f_val = T2**3 + K1 * T2**2 - K2
    df_val = 3 * T2**2 + 2 * K1 * T2
    T2_next = T2 - f_val / df_val
    if abs(T2_next - T2) < 1e-4:
        break
    T2 = T2_next

s2 = (w2 * L_span**2) / (8 * T2)
print(f"  - K1 = {K1:.1f} N, K2 = {K2:.4e} N^3")
print(f"  - Converged State 2 Tension at 85C = {T2:.1f} N")
print(f"  - State 2 Sag at 85C = {s2:.3f} m")

if abs(T2 - 29647.0) > 50.0:
    errors.append(f"State change tension mismatch: expected ~29647 N, got {T2:.1f} N")
if abs(s2 - 13.25) > 0.1:
    errors.append(f"State change sag mismatch: expected ~13.25 m, got {s2:.3f} m")

# -------------------------------------------------------------
# 3. Hillside Span Uplift Verification
# -------------------------------------------------------------
print("\n[CHECK 3] Hillside Uplift Mechanics...")
L_hill = 380.0
h_diff = 65.0
w_moose = 19.64
T_cold = 42000.0

x1 = L_hill / 2.0 - (T_cold * h_diff) / (w_moose * L_hill)
print(f"  - Vertex x1 = {x1:.2f} m")
if x1 >= 0:
    errors.append("Hillside uplift condition failed: x1 should be negative")
else:
    print(f"  - [PASS] Severe uplift confirmed (x1 = {x1:.2f} m < 0)")

# -------------------------------------------------------------
# 4. Tower Statics Equilibrium Verification
# -------------------------------------------------------------
print("\n[CHECK 4] Tower Push-Pull Base Statics...")
W_tot = 312.0  # kN
M_T = 11820.5  # kN.m
B_base = 10.0  # m

P_dead = W_tot / 4.0
F_couple = M_T / (2.0 * B_base)
R_comp = P_dead + F_couple
R_uplift = P_dead - F_couple

print(f"  - Gravity per leg = {P_dead:.2f} kN")
print(f"  - Overturning couple = {F_couple:.2f} kN")
print(f"  - Max Compression = {R_comp:.2f} kN")
print(f"  - Max Uplift      = {R_uplift:.2f} kN")

if abs(R_comp - 669.03) > 0.5:
    errors.append(f"Base compression mismatch: expected 669.03 kN, got {R_comp:.2f} kN")
if abs(R_uplift - (-513.03)) > 0.5:
    errors.append(f"Base uplift mismatch: expected -513.03 kN, got {R_uplift:.2f} kN")

# -------------------------------------------------------------
# 5. Angle Compression Capacity (IS 802)
# -------------------------------------------------------------
print("\n[CHECK 5] IS 802 Steel Angle Buckling...")
fy = 350.0  # MPa
E_steel = 200000.0  # MPa
Ag = 3459.0  # mm2 (ISA 150x150x12)
r_xx = 46.2  # mm
L_leg = 3200.0  # mm

lam = L_leg / r_xx
lam_c = math.pi * math.sqrt(2 * E_steel / fy)
F_cr = (1.0 - 0.5 * (lam / lam_c)**2) * fy
P_cap = Ag * F_cr * 1e-3  # kN
UR = R_comp / P_cap

print(f"  - Slenderness lambda = {lam:.2f} (<= 120)")
print(f"  - Critical lambda_c = {lam_c:.2f}")
print(f"  - Design Compressive Stress F_cr = {F_cr:.2f} N/mm2")
print(f"  - Member Capacity = {P_cap:.2f} kN")
print(f"  - Utilization Ratio UR = {UR:.3f}")

if lam > 120.0:
    errors.append(f"Slenderness exceeds limit: {lam:.2f} > 120")
if abs(P_cap - 953.27) > 5.0:
    errors.append(f"Capacity mismatch: expected ~953.27 kN, got {P_cap:.2f} kN")

# -------------------------------------------------------------
# 6. Frustum Uplift Volume Math
# -------------------------------------------------------------
print("\n[CHECK 6] Inverted Frustum Uplift Resistance...")
B1 = 2.80
Hs = 2.50
theta_rad = math.radians(12.0)
B2 = B1 + 2 * Hs * math.tan(theta_rad)
V_gross = (Hs / 3.0) * (B1**2 + B2**2 + B1 * B2)
cw = 0.60
V_soil = V_gross - cw**2 * Hs

print(f"  - Base B1 = {B1:.2f} m, Top B2 = {B2:.2f} m")
print(f"  - Gross Frustum Volume = {V_gross:.2f} m3")
print(f"  - Net Soil Volume = {V_soil:.2f} m3")

if abs(V_gross - 27.98) > 0.5:
    errors.append(f"Frustum volume mismatch: expected ~27.98 m3, got {V_gross:.2f} m3")

# -------------------------------------------------------------
# 7. Privacy Pattern Verification
# -------------------------------------------------------------
print("\n[CHECK 7] Zero Candidate Identifiers & Privacy Sweep...")
forbidden = [
    re.compile(r"\b(?:divya|divyansh|kashyap)\b", re.IGNORECASE),
    re.compile(r"\b221050\d{2}\b"),
    re.compile(r"\bvnit\b", re.IGNORECASE),
    re.compile(r"\bbridgerisk\b", re.IGNORECASE)
]
violations = 0
md_count = 0
for r, _, fs in os.walk(TARGET_DIR):
    for f in fs:
        if f.endswith(".md"):
            md_count += 1
            p = os.path.join(r, f)
            txt = open(p, encoding="utf-8", errors="replace").read()
            for pat in forbidden:
                found = pat.findall(txt)
                if found:
                    print(f"  [PRIVACY BREACH] in {f}: {found}")
                    violations += 1

print(f"  - Audited {md_count} Markdown files.")
if violations > 0:
    errors.append(f"{violations} privacy violations found")
else:
    print("  [PASS] Zero personal names, roll numbers, college names, or BridgeRisk detected.")

# -------------------------------------------------------------
# Summary
# -------------------------------------------------------------
print("\n" + "=" * 70)
print(f"AUDIT SUMMARY: {len(errors)} ERRORS (Audited {md_count} Markdown files)")
print("=" * 70)

if errors:
    print("[FAIL] Technical audit detected errors:")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)
else:
    print("[SUCCESS] All mathematical models, structural statics, and code provisions 100% verified!")
    sys.exit(0)
