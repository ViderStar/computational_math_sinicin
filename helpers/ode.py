from __future__ import annotations
from typing import Callable, Sequence

def runge_kutta_2(
    f_sys: Callable[[float, Sequence[float]], list[float]],
    x_range: tuple[float, float],
    u0: Sequence[float],
    h: float
) -> tuple[list[float], list[list[float]]]:
    """Runge-Kutta 2nd order (Predictor-Corrector / Modified Euler)"""
    x_start, x_end = x_range
    steps = int((x_end - x_start) / h) + 1
    
    xs = [x_start + i * h for i in range(steps)]
    us = [list(u0)]
    
    for i in range(len(xs) - 1):
        x = xs[i]
        u = us[-1]
        
        # Predictor (Euler step)
        k1 = f_sys(x, u)
        u_pred = [u[j] + h * k1[j] for j in range(len(u))]
        
        # Corrector
        k2 = f_sys(x + h, u_pred)
        u_next = [u[j] + 0.5 * h * (k1[j] + k2[j]) for j in range(len(u))]
        
        us.append(u_next)
        
    return xs, us








