# Week 3 - Sizing calculation and validation for the RC trainer wing
# This file checks the Week 2 method (uav_wing.py) and sizes the wing.

import math

# ----- Inputs (same as Week 2, plus weight) -----
rho = 1.225          # air density (kg/m^3)
g = 9.81             # gravity (m/s^2)
V = 15               # cruise speed (m/s)
span = 1.4           # wing span (m)
chord = 0.25         # wing chord (m)
weight_kg = 1.5      # ASSUMED flying weight (kg) - change to your real value
S = span * chord     # wing area (m^2)
AR = span**2 / S     # aspect ratio
W = weight_kg * g    # weight (N)

a0 = 2 * math.pi * math.pi / 180   # 2D lift slope (per degree), Week 2 value
e = 0.9                            # span efficiency factor (assumed)

# ----- Step 1: Finite wing correction (the check on Week 2) -----
a_3d = a0 / (1 + (a0 * 180 / math.pi) / (math.pi * e * AR))
print(f"AR = {AR:.2f}")
print(f"Lift slope 2D (Week 2) = {a0:.4f} per deg")
print(f"Lift slope 3D (corrected) = {a_3d:.4f} per deg")
print(f"Week 2 overestimated the slope by {100*(a0-a_3d)/a_3d:.0f}%")
print()

# ----- Step 2: Compare with published airfoil data -----
# Published zero-lift angles (Abbott and von Doenhoff): 2412 = -2, 4412 = -4
print("Zero-lift angle check (model vs published):")
for name, model, pub in [("NACA 2412", -2.1, -2.0), ("NACA 4412", -4.0, -4.0)]:
    print(f"  {name}: model {model}, published {pub}, difference {model-pub:+.1f} deg")
# Published cl for NACA 4412 at 4 deg = 0.83 (2D, textbook value)
cl_model = a0 * (4 - (-4.0))
print(f"NACA 4412 cl at 4 deg: model {cl_model:.2f}, published 0.83, "
      f"error {100*(cl_model-0.83)/0.83:.1f}%")
print()

# ----- Step 3: Sizing - lift needed for level flight -----
q = 0.5 * rho * V**2
CL_req = W / (q * S)
print(f"Weight = {W:.1f} N, dynamic pressure q = {q:.1f} Pa")
print(f"CL required for level flight = {CL_req:.2f}")
wing_loading = weight_kg * 1000 / (S * 100)    # g/dm^2
print(f"Wing area S = {S:.2f} m^2 = {S*100:.0f} dm^2")
print(f"Wing loading = {wing_loading:.0f} g/dm^2 (published trainers: about 40-60)")
print()

print("Angle of attack needed (Week 2 method vs corrected):")
for name, alpha0 in [("NACA 2412", -2.1), ("NACA 4412", -4.0), ("Clark Y", -3.5)]:
    old = CL_req / a0 + alpha0
    new = CL_req / a_3d + alpha0
    print(f"  {name}: Week 2 = {old:.1f} deg, corrected = {new:.1f} deg")
print()

# ----- Step 4: Stall speed and area needed (CLmax is an assumption) -----
print("Stall speed for different CLmax (wing, assumed):")
for CLmax in [1.0, 1.2, 1.4]:
    Vs = math.sqrt(2 * W / (rho * S * CLmax))
    print(f"  CLmax = {CLmax}: stall speed = {Vs:.1f} m/s ({Vs*3.6:.0f} km/h)")
print()

# ----- Step 5: Sensitivity (how much do errors change the answer?) -----
print("Sensitivity of CL required:")
for label, w_f, v_f in [("weight +10%", 1.1, 1.0), ("weight -10%", 0.9, 1.0),
                        ("speed +10%", 1.0, 1.1), ("speed -10%", 1.0, 0.9)]:
    CL_new = (W * w_f) / (0.5 * rho * (V * v_f)**2 * S)
    print(f"  {label}: CL = {CL_new:.2f} ({100*(CL_new-CL_req)/CL_req:+.0f}%)")
for e_test in [0.8, 1.0]:
    a_t = a0 / (1 + (a0 * 180 / math.pi) / (math.pi * e_test * AR))
    print(f"  e = {e_test}: lift slope = {a_t:.4f} per deg ({100*(a_t-a_3d)/a_3d:+.1f}%)")
