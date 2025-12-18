from __future__ import annotations
import math
import sys
import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from configs import cfg
from helpers.nonlinear import solve_wegstein

def f(x: float) -> float:
    # From Table 5.1: f(x) = e^x/x^3 - sin^3(x) - 2
    # Note: variant 4 says e^x/x^3 - sin^3(x) - 2
    return math.exp(x) / (x**3) - (math.sin(x)**3) - 2.0

def main():
    a, b = 4.0, 7.0
    eps = 1e-4
    
    # The problem asks to find all 3 roots in [a, b]
    # We can scan the interval to find starting points
    roots = []
    step = 0.5
    curr = a
    while curr < b:
        if f(curr) * f(curr + step) < 0:
            # Root between curr and curr + step
            res, iters, hist = solve_wegstein(f, curr, eps, cfg.MAX_ITER)
            roots.append((res, iters, hist))
        curr += step
    
    print(f"Variant 4: Solving f(x)=0 on [{a}, {b}] using Wegstein (MV)")
    for i, (r, it, hist) in enumerate(roots):
        print(f"Root {i+1}: {r:15.8f} (iters: {it})")
        
    out_dir = Path(__file__).resolve().parent / "out"
    out_dir.mkdir(parents=True, exist_ok=True)
    with (out_dir / "roots.csv").open("w", newline="") as f_out:
        writer = csv.writer(f_out)
        writer.writerow(["root_index", "x", "iters"])
        for i, (r, it, _) in enumerate(roots):
            writer.writerow([i+1, cfg.FLOAT_FMT.format(r), it])

    # Plotting
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        return

    # 1. Plot function and roots
    xs = [a + i*(b-a)/200 for i in range(201)]
    ys = [f(x) for x in xs]
    plt.figure(figsize=(10, 5))
    plt.plot(xs, ys, 'b-', label='f(x)')
    plt.axhline(0, color='black', lw=1)
    for i, (r, it, hist) in enumerate(roots):
        plt.plot(r, 0, 'ro', label=f'Root {i+1}' if i==0 else "")
    plt.title("Function and its roots")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.grid(True)
    plt.savefig(out_dir / "function_roots.png", dpi=160)

    # 2. Plot convergence for the first root
    if roots:
        plt.figure(figsize=(6, 4))
        hist = roots[0][2]
        diffs = [abs(hist[i] - hist[i-1]) for i in range(1, len(hist))]
        plt.semilogy(range(1, len(hist)), diffs, 'o-')
        plt.xlabel("iteration")
        plt.ylabel("|x_k - x_k-1|")
        plt.title("Convergence history (Root 1)")
        plt.grid(True)
        plt.savefig(out_dir / "convergence.png", dpi=160)
    
    print(f"Graphs saved to {out_dir}")

if __name__ == "__main__":
    main()

