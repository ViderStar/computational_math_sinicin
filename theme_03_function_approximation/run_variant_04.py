from __future__ import annotations

import csv
import math
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from configs import cfg
from helpers.polynomials import poly_eval, poly_fit_interpolation


def f(x: float) -> float:
    return math.exp(x) / (x**3) - (math.sin(x) ** 3)


def linspace(a: float, b: float, n: int) -> list[float]:
    if n < 2:
        return [a]
    h = (b - a) / (n - 1)
    return [a + i * h for i in range(n)]


def main() -> None:
    a = 4.0
    b = 7.0
    m = 4
    degree = 3

    xs = linspace(a, b, m)
    ys = [f(x) for x in xs]

    coeffs = poly_fit_interpolation(xs, ys, degree=degree)

    xj = linspace(a, b, 21)
    rows = []
    for x in xj:
        fx = f(x)
        px = poly_eval(coeffs, x)
        rows.append((x, fx, px, fx - px))

    out_dir = Path(__file__).resolve().parent / "out"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_csv = out_dir / "variant_04_table.csv"
    with out_csv.open("w", encoding="utf-8", newline="") as f_out:
        w = csv.writer(f_out)
        w.writerow(["x", "f(x)", "phi(x)", "d(x)=f-phi"])
        for x, fx, px, dx in rows:
            w.writerow(
                [
                    cfg.FLOAT_FMT.format(x),
                    cfg.FLOAT_FMT.format(fx),
                    cfg.FLOAT_FMT.format(px),
                    cfg.FLOAT_FMT.format(dx),
                ]
            )

    max_err = max(abs(dx) for *_, dx in rows)

    print("Variant 4 (POG): f(x)=exp(x)/x^3 - sin^3(x)")
    print(f"interval: [{a}, {b}], m={m}, degree={degree}")
    print("coeffs =", [cfg.FLOAT_FMT.format(c) for c in coeffs])
    print("max|d(x)| =", cfg.FLOAT_FMT.format(max_err))
    print("csv:", out_csv)

    try:
        import matplotlib.pyplot as plt  # type: ignore
    except Exception:
        return

    xs_plot = [x for x, *_ in rows]
    f_plot = [fx for _, fx, *_ in rows]
    p_plot = [px for _, _, px, _ in rows]
    d_plot = [dx for *_, dx in rows]

    plt.figure(figsize=(9, 4))
    plt.plot(xs_plot, f_plot, label="f(x)")
    plt.plot(xs_plot, p_plot, label="phi(x)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    out_png1 = out_dir / "f_vs_phi.png"
    plt.savefig(out_png1, dpi=160)

    plt.figure(figsize=(9, 3))
    plt.plot(xs_plot, d_plot, label="d(x)=f-phi")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    out_png2 = out_dir / "error.png"
    plt.savefig(out_png2, dpi=160)

    print("png:", out_png1)
    print("png:", out_png2)


if __name__ == "__main__":
    main()


