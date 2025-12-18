from __future__ import annotations

import csv
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from configs import cfg
from helpers.linear_algebra import frange, norm_inf, residual, seidel_sor


def build_system(q: float, d: float) -> tuple[list[list[float]], list[float]]:
    a = [
        [q, 1.0, 0.0, 0.0, 0.0],
        [1.0, -2.0, 1.0, 0.0, 0.0],
        [0.0, 1.0, -2.0, 1.0, 0.0],
        [0.0, 0.0, 1.0, -2.0, 1.0],
        [0.0, 0.0, 0.0, 1.0, q],
    ]
    b = [0.0, d, d, d, 0.0]
    return a, b


def try_sor_iters(a: list[list[float]], b: list[float], omega: float, eps: float) -> int | None:
    try:
        return seidel_sor(a, b, omega=omega, eps=eps, max_iter=cfg.MAX_ITER).iters
    except RuntimeError:
        return None


def main() -> None:
    q = -2.57
    d = 2.0
    eps = 1e-4

    a, b_vec = build_system(q=q, d=d)

    rows: list[tuple[float, int | None]] = []
    for omega in frange(0.2, 2.0, 0.2):
        iters = try_sor_iters(a, b_vec, omega=omega, eps=eps)
        rows.append((omega, iters))

    best = min((r for r in rows if r[1] is not None), key=lambda r: r[1])
    best_omega, best_iters = best[0], int(best[1])

    res = seidel_sor(a, b_vec, omega=best_omega, eps=eps, max_iter=cfg.MAX_ITER)
    r = residual(a, res.x, b_vec)

    out_dir = Path(__file__).resolve().parent / "out"
    out_dir.mkdir(parents=True, exist_ok=True)

    out_csv = out_dir / "iters_vs_omega.csv"
    with out_csv.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["omega", "iters"])
        for omega, iters in rows:
            w.writerow([cfg.FLOAT_FMT.format(omega), "" if iters is None else iters])

    print(f"q={q}, d={d}, eps={eps}")
    print(f"best omega={best_omega}, iters={best_iters}")
    print("x =", [cfg.FLOAT_FMT.format(v) for v in res.x])
    print("||Ax-b||_inf =", cfg.FLOAT_FMT.format(norm_inf(r)))
    print("csv:", out_csv)

    try:
        import matplotlib.pyplot as plt  # type: ignore
    except Exception:
        return

    xs = [omega for omega, iters in rows if iters is not None]
    ys = [iters for omega, iters in rows if iters is not None]
    plt.figure(figsize=(8, 4))
    plt.plot(xs, ys, marker="o")
    plt.xlabel("omega")
    plt.ylabel("iterations")
    plt.grid(True)
    out_png = out_dir / "iters_vs_omega.png"
    plt.tight_layout()
    plt.savefig(out_png, dpi=160)
    print("png:", out_png)


if __name__ == "__main__":
    main()


