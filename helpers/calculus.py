from __future__ import annotations
from typing import Callable, Sequence

def deriv_central(f: Callable[[float], float], x: float, h: float) -> float:
    """Central difference for 1st derivative: f'(x) approx [f(x+h) - f(x-h)] / (2h)"""
    return (f(x + h) - f(x - h)) / (2 * h)

def deriv2_central(f: Callable[[float], float], x: float, h: float) -> float:
    """Central difference for 2nd derivative: f''(x) approx [f(x+h) - 2f(x) + f(x-h)] / (h^2)"""
    return (f(x + h) - 2 * f(x) + f(x - h)) / (h**2)

def deriv_forward(f: Callable[[float], float], x: float, h: float) -> float:
    """Forward difference for 1st derivative (at left boundary)"""
    return (f(x + h) - f(x)) / h

def deriv_backward(f: Callable[[float], float], x: float, h: float) -> float:
    """Backward difference for 1st derivative (at right boundary)"""
    return (f(x) - f(x - h)) / h

def integral_simpson(f: Callable[[float], float], a: float, b: float, m: int) -> float:
    """Simpson's rule for integral with m intervals (m must be even for standard, 
    but here we use the composite version from the book)"""
    h = (b - a) / m
    s = f(a) + f(b)
    for i in range(1, m):
        coeff = 4 if i % 2 != 0 else 2
        s += coeff * f(a + i * h)
    return s * h / 3

def integral_trapezoid(f: Callable[[float], float], a: float, b: float, m: int) -> float:
    h = (b - a) / m
    s = 0.5 * (f(a) + f(b))
    for i in range(1, m):
        s += f(a + i * h)
    return s * h

def integral_midpoint(f: Callable[[float], float], a: float, b: float, m: int) -> float:
    h = (b - a) / m
    s = 0.0
    for i in range(m):
        s += f(a + (i + 0.5) * h)
    return s * h

def integral_auto(f: Callable[[float], float], a: float, b: float, eps: float, max_intervals: int = 1000000) -> tuple[float, int]:
    """Automatic step selection using Simpson's rule and Runge's estimation"""
    m = 2
    i1 = integral_simpson(f, a, b, m)
    while m < max_intervals:
        m *= 2
        i2 = integral_simpson(f, a, b, m)
        if abs(i2 - i1) / 15.0 < eps: # Simpson error estimation
            return i2, m
        i1 = i2
    return i1, m








