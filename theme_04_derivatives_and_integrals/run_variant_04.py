from __future__ import annotations
import math
import sys
import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from configs import cfg
from helpers.calculus import deriv_central, deriv2_central, deriv_forward, deriv_backward, integral_auto

def f(x: float) -> float:
    return math.exp(x) / (x**3) - (math.sin(x)**3)

def df_exact(x: float) -> float:
    # (e^x * x^3 - e^x * 3x^2) / x^6 - 3*sin^2(x)*cos(x)
    return (math.exp(x) * (x - 3)) / (x**4) - 3 * (math.sin(x)**2) * math.cos(x)

def d2f_exact(x: float) -> float:
    # d/dx [(e^x(x-3))/x^4] - d/dx [3sin^2(x)cos(x)]
    # First part: [ (e^x(x-3) + e^x)*x^4 - e^x(x-3)*4x^3 ] / x^8
    # = [ e^x(x-2)*x^4 - 4x^3*e^x(x-3) ] / x^8 = e^x [ x(x-2) - 4(x-3) ] / x^5
    # = e^x [ x^2 - 2x - 4x + 12 ] / x^5 = e^x (x^2 - 6x + 12) / x^5
    part1 = math.exp(x) * (x**2 - 6*x + 12) / (x**5)
    # Second part: 3 * [ 2*sin(x)*cos(x)*cos(x) - sin^2(x)*sin(x) ]
    # = 3 * [ 2*sin(x)*cos^2(x) - sin^3(x) ]
    part2 = 3 * (2 * math.sin(x) * (math.cos(x)**2) - (math.sin(x)**3))
    return part1 - part2

def main():
    a, b = 4.0, 7.0
    h_vals = [0.2, 0.1, 0.05]
    eps_vals = [0.1, 0.01, 0.001]
    
    out_dir = Path(__file__).resolve().parent / "out"
    out_dir.mkdir(parents=True, exist_ok=True)
    
    # Differentiation table
    # Points xj = a + (j-1)*(b-a)/20, j=1..21
    xj = [a + (j-1)*(b-a)/20 for j in range(1, 22)]
    
    with (out_dir / "differentiation.csv").open("w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["x", "h", "df_exact", "df_num", "df_err", "d2f_exact", "d2f_num", "d2f_err"])
        
        for h in h_vals:
            for i, x in enumerate(xj):
                dfe = df_exact(x)
                if i == 0:
                    dfn = deriv_forward(f, x, h)
                elif i == len(xj) - 1:
                    dfn = deriv_backward(f, x, h)
                else:
                    dfn = deriv_central(f, x, h)
                
                d2fe = d2f_exact(x)
                if i == 0 or i == len(xj) - 1:
                    d2fn = float('nan')
                else:
                    d2fn = deriv2_central(f, x, h)
                
                writer.writerow([
                    cfg.FLOAT_FMT.format(x), h, 
                    cfg.FLOAT_FMT.format(dfe), cfg.FLOAT_FMT.format(dfn), cfg.FLOAT_FMT.format(abs(dfe-dfn)),
                    cfg.FLOAT_FMT.format(d2fe), cfg.FLOAT_FMT.format(d2fn), cfg.FLOAT_FMT.format(abs(d2fe-d2fn))
                ])

    # Integration table
    # Exact integral is hard to find analytically for this function easily,
    # but the book says the value is 6.118 for variant 4.
    exact_integral = 6.118 # From book table
    
    print(f"Variant 4: Integration of f(x) on [{a}, {b}]")
    print(f"{'eps':>10} | {'Result':>15} | {'Intervals':>10} | {'Error':>15}")
    print("-" * 60)
    int_results = []
    for eps in eps_vals:
        res, m = integral_auto(f, a, b, eps)
        int_results.append((eps, res, m))
        print(f"{eps:10.3f} | {res:15.8f} | {m:10d} | {abs(res - exact_integral):15.8f}")

    # Plotting
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        return

    # 1. Plot derivatives at best h
    h_best = 0.05
    xj_fine = [a + (j-1)*(b-a)/100 for j in range(1, 102)]
    df_e = [df_exact(x) for x in xj_fine]
    df_n = []
    for x in xj_fine:
        if x == a: df_n.append(deriv_forward(f, x, h_best))
        elif x == b: df_n.append(deriv_backward(f, x, h_best))
        else: df_n.append(deriv_central(f, x, h_best))

    plt.figure(figsize=(10, 5))
    plt.subplot(1, 2, 1)
    plt.plot(xj_fine, df_e, 'k-', label='Exact df/dx')
    plt.plot(xj_fine, df_n, 'r--', label='Num df/dx (h=0.05)')
    plt.title("First Derivative")
    plt.legend()
    plt.grid(True)

    d2f_e = [d2f_exact(x) for x in xj_fine]
    d2f_n = [deriv2_central(f, x, h_best) if a < x < b else float('nan') for x in xj_fine]
    plt.subplot(1, 2, 2)
    plt.plot(xj_fine, d2f_e, 'k-', label="Exact d2f/dx2")
    plt.plot(xj_fine, d2f_n, 'b--', label="Num d2f/dx2 (h=0.05)")
    plt.title("Second Derivative")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(out_dir / "derivatives.png", dpi=160)

    # 2. Plot integral error
    plt.figure(figsize=(6, 4))
    epss = [r[0] for r in int_results]
    intervals = [r[2] for r in int_results]
    plt.loglog(epss, intervals, 'o-')
    plt.xlabel("epsilon")
    plt.ylabel("intervals needed")
    plt.title("Integration convergence")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(out_dir / "integration_convergence.png", dpi=160)
    print(f"Graphs saved to {out_dir}")

if __name__ == "__main__":
    main()

