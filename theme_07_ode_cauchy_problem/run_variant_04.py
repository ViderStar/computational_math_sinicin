from __future__ import annotations
import math
import sys
import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from configs import cfg
from helpers.ode import runge_kutta_2

def f_sys(x: float, u: Sequence[float]) -> list[float]:
    # Variant 4:
    # u1' = (u1 * e^x) / (x * u2)
    # u2' = 2*u1 + u2 - 4*x
    u1, u2 = u
    du1 = (u1 * math.exp(x)) / (x * u2)
    du2 = 2 * u1 + u2 - 4 * x
    return [du1, du2]

def u_exact(x: float) -> list[float]:
    return [2 * x, math.exp(x)]

def main():
    a, b = 1.0, 4.0
    u0 = [2.0 * a, math.exp(a)]
    
    target_eps = 1e-4
    h = (b - a) / 10.0
    
    print(f"Variant 4: ODE Cauchy Problem on [{a}, {b}] using RK2 (M4)")
    print(f"{'h':>10} | {'Max Error U1':>15} | {'Max Error U2':>15}")
    print("-" * 50)
    
    while True:
        xs, us = runge_kutta_2(f_sys, (a, b), u0, h)
        
        max_err1 = 0.0
        max_err2 = 0.0
        for x, u in zip(xs, us):
            ex = u_exact(x)
            max_err1 = max(max_err1, abs(u[0] - ex[0]))
            max_err2 = max(max_err2, abs(u[1] - ex[1]))
            
        print(f"{h:10.5f} | {max_err1:15.8f} | {max_err2:15.8f}")
        
        if max(max_err1, max_err2) < target_eps:
            break
        h /= 2.0
        if h < 1e-6: break

    out_dir = Path(__file__).resolve().parent / "out"
    out_dir.mkdir(parents=True, exist_ok=True)
    with (out_dir / "solution.csv").open("w", newline="") as f_out:
        writer = csv.writer(f_out)
        writer.writerow(["x", "u1_num", "u1_exact", "u2_num", "u2_exact"])
        for x, u in zip(xs, us):
            ex = u_exact(x)
            writer.writerow([x, u[0], ex[0], u[1], ex[1]])

    # Plotting
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        return

    plt.figure(figsize=(12, 5))
    
    # Plot u1
    plt.subplot(1, 2, 1)
    plt.plot(xs, [u[0] for u in us], 'r--', label='u1 numerical')
    plt.plot(xs, [u_exact(x)[0] for x in xs], 'k-', alpha=0.5, label='u1 exact')
    plt.title("Solution u1")
    plt.xlabel("x")
    plt.ylabel("u1")
    plt.legend()
    plt.grid(True)

    # Plot u2
    plt.subplot(1, 2, 2)
    plt.plot(xs, [u[1] for u in us], 'b--', label='u2 numerical')
    plt.plot(xs, [u_exact(x)[1] for x in xs], 'k-', alpha=0.5, label='u2 exact')
    plt.title("Solution u2")
    plt.xlabel("x")
    plt.ylabel("u2")
    plt.legend()
    plt.grid(True)
    
    plt.tight_layout()
    plt.savefig(out_dir / "ode_solution.png", dpi=160)
    print(f"Graphs saved to {out_dir}")

if __name__ == "__main__":
    main()

