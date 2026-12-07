# Wing lift comparison for a small RC trainer
# Simple method: Cl = a * (alpha - alpha_L0), then Lift = 0.5 * rho * V^2 * S * Cl

import math

# ----- Inputs -----
rho = 1.225        # air density (kg/m^3)
V = 15             # flight speed (m/s)
span = 1.4         # wing span (m)
chord = 0.25       # wing chord (m)
S = span * chord   # wing area (m^2)
a = 2 * math.pi * math.pi / 180   # lift slope per degree (about 0.11)

# Approximate zero-lift angle for each airfoil (degrees)
airfoils = {
    "NACA 2412": -2.1,
    "NACA 4412": -4.0,
    "Clark Y": -3.5,
}

angles = [0, 2, 4, 6, 8, 10]   # angle of attack (degrees)

print("Wing area S =", round(S, 3), "m^2, Speed V =", V, "m/s")
print()

results = {}
for name, alpha0 in airfoils.items():
    print(name)
    print("Angle(deg)   Cl      Lift(N)")
    lifts = []
    for alpha in angles:
        Cl = a * (alpha - alpha0)
        L = 0.5 * rho * V**2 * S * Cl
        lifts.append(L)
        print(f"{alpha:6}      {Cl:5.2f}   {L:7.2f}")
    results[name] = lifts
    print()

# ----- Graph (needs matplotlib) -----
try:
    import matplotlib.pyplot as plt
    for name, lifts in results.items():
        plt.plot(angles, lifts, marker="o", label=name)
    plt.xlabel("Angle of attack (deg)")
    plt.ylabel("Lift (N)")
    plt.title("Lift comparison of 3 airfoils")
    plt.legend()
    plt.grid(True)
    plt.savefig("lift_graph.png")
    plt.show()
except ImportError:
    print("matplotlib is not installed. Graph skipped.")