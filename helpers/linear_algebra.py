from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Sequence


def norm_inf(x: Sequence[float]) -> float:
    return max((abs(v) for v in x), default=0.0)


def mat_vec_mul(a: Sequence[Sequence[float]], x: Sequence[float]) -> list[float]:
    return [sum(a[i][j] * x[j] for j in range(len(x))) for i in range(len(a))]


def vec_sub(a: Sequence[float], b: Sequence[float]) -> list[float]:
    return [a[i] - b[i] for i in range(len(a))]


def residual(a: Sequence[Sequence[float]], x: Sequence[float], b: Sequence[float]) -> list[float]:
    return vec_sub(mat_vec_mul(a, x), b)


@dataclass(frozen=True)
class IterationResult:
    x: list[float]
    iters: int


def gauss_solve(a: Sequence[Sequence[float]], b: Sequence[float]) -> list[float]:
    n = len(a)
    m = [list(row) + [b[i]] for i, row in enumerate(a)]

    for col in range(n):
        pivot_row = max(range(col, n), key=lambda r: abs(m[r][col]))
        if m[pivot_row][col] == 0:
            raise ValueError("Singular matrix")
        if pivot_row != col:
            m[col], m[pivot_row] = m[pivot_row], m[col]

        piv = m[col][col]
        for j in range(col, n + 1):
            m[col][j] /= piv

        for r in range(col + 1, n):
            factor = m[r][col]
            if factor == 0:
                continue
            for j in range(col, n + 1):
                m[r][j] -= factor * m[col][j]

    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        x[i] = m[i][n] - sum(m[i][j] * x[j] for j in range(i + 1, n))
    return x


def thomas_solve(
    a_sub: Sequence[float],
    a_diag: Sequence[float],
    a_super: Sequence[float],
    d: Sequence[float],
) -> list[float]:
    n = len(a_diag)
    if len(a_sub) != n - 1 or len(a_super) != n - 1 or len(d) != n:
        raise ValueError("Invalid tridiagonal sizes")

    c = [0.0] * (n - 1)
    dd = [0.0] * n

    c[0] = a_super[0] / a_diag[0]
    dd[0] = d[0] / a_diag[0]
    for i in range(1, n - 1):
        denom = a_diag[i] - a_sub[i - 1] * c[i - 1]
        c[i] = a_super[i] / denom
        dd[i] = (d[i] - a_sub[i - 1] * dd[i - 1]) / denom

    denom_last = a_diag[n - 1] - a_sub[n - 2] * c[n - 2]
    dd[n - 1] = (d[n - 1] - a_sub[n - 2] * dd[n - 2]) / denom_last

    x = [0.0] * n
    x[n - 1] = dd[n - 1]
    for i in range(n - 2, -1, -1):
        x[i] = dd[i] - c[i] * x[i + 1]
    return x


def cholesky_solve(a: Sequence[Sequence[float]], b: Sequence[float]) -> list[float]:
    n = len(a)
    l = [[0.0] * n for _ in range(n)]

    for i in range(n):
        for j in range(i + 1):
            s = sum(l[i][k] * l[j][k] for k in range(j))
            if i == j:
                v = a[i][i] - s
                if v <= 0:
                    raise ValueError("Matrix is not SPD")
                l[i][j] = v**0.5
            else:
                l[i][j] = (a[i][j] - s) / l[j][j]

    y = [0.0] * n
    for i in range(n):
        y[i] = (b[i] - sum(l[i][k] * y[k] for k in range(i))) / l[i][i]

    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (y[i] - sum(l[k][i] * x[k] for k in range(i + 1, n))) / l[i][i]
    return x


def jacobi(
    a: Sequence[Sequence[float]],
    b: Sequence[float],
    eps: float,
    max_iter: int,
    x0: Sequence[float] | None = None,
) -> IterationResult:
    n = len(a)
    x = list(x0) if x0 is not None else [0.0] * n
    x_new = [0.0] * n

    for it in range(1, max_iter + 1):
        for i in range(n):
            s = sum(a[i][j] * x[j] for j in range(n) if j != i)
            x_new[i] = (b[i] - s) / a[i][i]
        if norm_inf(vec_sub(x_new, x)) < eps:
            return IterationResult(x=list(x_new), iters=it)
        x, x_new = x_new, x

    raise RuntimeError("Jacobi did not converge")


def seidel_sor(
    a: Sequence[Sequence[float]],
    b: Sequence[float],
    omega: float,
    eps: float,
    max_iter: int,
    x0: Sequence[float] | None = None,
) -> IterationResult:
    n = len(a)
    x = list(x0) if x0 is not None else [0.0] * n

    for it in range(1, max_iter + 1):
        x_prev = list(x)
        for i in range(n):
            s1 = sum(a[i][j] * x[j] for j in range(i))
            s2 = sum(a[i][j] * x_prev[j] for j in range(i + 1, n))
            x_gs = (b[i] - s1 - s2) / a[i][i]
            x[i] = (1.0 - omega) * x_prev[i] + omega * x_gs
        if norm_inf(vec_sub(x, x_prev)) < eps:
            return IterationResult(x=x, iters=it)

    raise RuntimeError("Seidel/SOR did not converge")


def frange(start: float, stop: float, step: float) -> Iterable[float]:
    v = start
    while v <= stop + 1e-12:
        yield v
        v += step






