from __future__ import annotations
import math
import sys
import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from configs import cfg
from helpers.optimization import minimize_quadratic

def f(x: float) -> float:
    # Table 6.1, Variant 4: f(x) = e^x/x^3 - 30*cos(x)
    return math.exp(x) / (x**3) - 30.0 * math.cos(x)

def main():
    a, b = 0.2, 12.0
    eps_vals = [1e-2, 1e-3, 1e-4, 1e-5]
    
    # Points to start quadratic interpolation (need 3 points x1 < x2 < x3 with f(x2) < f(x1,x3))
    # For f(x) = exp(x)/x^3 - 30*cos(x) on [0.2, 12.0]
    # Local mins are roughly near 2*pi*k
    starts = [(0.1, 0.5, 1.0), (5.5, 6.2, 7.0), (11.0, 11.5, 12.0)]
    
    out_dir = Path(__file__).resolve().parent / "out"
    out_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"Variant 4: Minimizing f(x) on [{a}, {b}] using MP2")
    
    results = []
    for eps in eps_vals:
        # Using the middle one for the eps dependence check
        x_min, iters = minimize_quadratic(f, 5.5, 6.2, 7.0, eps, 100)
        results.append((eps, x_min, iters))
        print(f"eps={eps:.1e} | x_min={x_min:10.6f} | iters={iters}")

    with (out_dir / "eps_iters.csv").open("w", newline="") as f_out:
        writer = csv.writer(f_out)
        writer.writerow(["eps", "iters"])
        for eps, _, it in results:
            writer.writerow([eps, it])

    # Plotting
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        return

    # 1. Plot function and found minimums
    xs = [a + i*(b-a)/200 for i in range(201)]
    ys = [f(x) for x in xs]
    plt.figure(figsize=(10, 5))
    plt.plot(xs, ys, 'b-', label='f(x)')
    # Just show the minimum we found in results
    x_min_found = results[-1][1]
    plt.plot(x_min_found, f(x_min_found), 'ro', label='Minimum')
    plt.title("Function and found minimum")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.legend()
    plt.grid(True)
    plt.savefig(out_dir / "function_min.png", dpi=160)

    # 2. Plot iterations vs epsilon
    plt.figure(figsize=(6, 4))
    epss = [r[0] for r in results]
    iters = [r[2] for r in results]
    plt.semilogx(epss, iters, 'o-')
    plt.gca().invert_xaxis()
    plt.xlabel("epsilon")
    plt.ylabel("iterations")
    plt.title("Iterations vs precision")
    plt.grid(True)
    plt.savefig(out_dir / "iters_vs_eps.png", dpi=160)
    
    print(f"Graphs saved to {out_dir}")

if __name__ == "__main__":
    main()

