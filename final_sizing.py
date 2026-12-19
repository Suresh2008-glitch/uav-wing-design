# Week 4 - Final sizing for the UAV wing, using the Week 1 requirements
# Requirements used: R1 payload >= 1 kg, R3 cruise speed about 20 m/s,
# R4 max take-off weight < 5 kg, R5 wingspan <= 2 m.

import math

# ----- Inputs -----
rho = 1.225           # air density (kg/m^3)
g = 9.81              # gravity (m/s^2)
V = 20                # cruise speed (m/s)            [R3]
span = 1.8            # wing span (m)                 [R5: must be <= 2.0]
chord = 0.33          # wing chord (m)
mtow_kg = 3.0         # ASSUMED take-off weight (kg): 1 kg payload + 2 kg aircraft
e = 0.9               # span efficiency (assumed)
CLmax_list = [1.0, 1.2, 1.4]   # assumed wing CLmax values

S = span * chord
AR = span**2 / S
W = mtow_kg * g

# 2D lift slope and finite-wing lift slope (per degree)
a0 = 2 * math.pi * math.pi / 180
a = a0 / (1 + (a0 * 180 / math.pi) / (math.pi * e * AR))

airfoils = {"NACA 2412": -2.1, "NACA 4412": -4.0, "Clark Y": -3.5}

print(f"Wing area S = {S:.3f} m2, aspect ratio AR = {AR:.2f}")
print(f"Finite-wing lift slope = {a:.4f} per deg")

# ----- Cruise condition -----
q = 0.5 * rho * V**2
CL_req = W / (q * S)
loading = mtow_kg * 1000 / (S * 100)
print(f"\nCL required at {V} m/s = {CL_req:.2f}")
print(f"Wing loading = {loading:.0f} g/dm2 (published trainers: about 40-60)")
print("\nAngle of attack needed at cruise:")
for name, alpha0 in airfoils.items():
    print(f"  {name}: {CL_req / a + alpha0:.1f} deg")

# ----- Stall speed -----
print("\nStall speed:")
for CLmax in CLmax_list:
    Vs = math.sqrt(2 * W / (rho * S * CLmax))
    print(f"  CLmax = {CLmax}: {Vs:.1f} m/s ({Vs*3.6:.0f} km/h), cruise/stall ratio {V/Vs:.1f}")

# ----- Sensitivity to take-off weight -----
print("\nEffect of take-off weight:")
for m in [2.5, 3.0, 3.5, 4.0]:
    Wm = m * g
    CL = Wm / (q * S)
    ld = m * 1000 / (S * 100)
    print(f"  {m} kg: CL required = {CL:.2f}, wing loading = {ld:.0f} g/dm2")

# ----- Requirement checks -----
print("\nRequirement checks:")
print(f"  R3 cruise speed about 20 m/s: used {V} m/s -> OK")
print(f"  R4 take-off weight < 5 kg: assumed {mtow_kg} kg -> {'OK' if mtow_kg < 5 else 'NOT OK'}")
print(f"  R5 wingspan <= 2 m: {span} m -> {'OK' if span <= 2 else 'NOT OK'}")
print("  R1 payload >= 1 kg: 1 kg is included in the assumed weight (needs a weight budget)")
print("  R2 endurance >= 45 min: not analysed yet (needs drag and battery data)")
