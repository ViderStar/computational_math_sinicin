from __future__ import annotations

from typing import Sequence

from helpers.linear_algebra import gauss_solve


def poly_eval(coeffs: Sequence[float], x: float) -> float:
    y = 0.0
    p = 1.0
    for c in coeffs:
        y += c * p
        p *= x
    return y


def poly_fit_interpolation(xs: Sequence[float], ys: Sequence[float], degree: int) -> list[float]:
    n = degree + 1
    if len(xs) != len(ys) or len(xs) != n:
        raise ValueError("Need exactly degree+1 nodes for interpolation")

    a = [[xs[i] ** k for k in range(n)] for i in range(n)]
    return gauss_solve(a, list(ys))






