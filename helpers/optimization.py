from __future__ import annotations
from typing import Callable

def minimize_quadratic(f: Callable[[float], float], x1: float, x2: float, x3: float, eps: float, max_iter: int) -> tuple[float, int]:
    """Quadratic interpolation method (MP2) for minimization.
    Requires 3 points x1 < x2 < x3 such that f(x2) < f(x1) and f(x2) < f(x3).
    """
    # Ensure points are ordered
    pts = sorted([x1, x2, x3])
    x1, x2, x3 = pts[0], pts[1], pts[2]
    
    for i in range(1, max_iter + 1):
        f1, f2, f3 = f(x1), f(x2), f(x3)
        
        # Numerator and denominator for the vertex of the parabola
        num = (x2 - x1)**2 * (f2 - f3) - (x2 - x3)**2 * (f2 - f1)
        den = (x2 - x1) * (f2 - f3) - (x2 - x3) * (f2 - f1)
        
        if abs(den) < 1e-18:
            return x2, i
            
        x_new = x2 - 0.5 * num / den
        
        if abs(x_new - x2) < eps:
            return x_new, i
            
        f_new = f(x_new)
        
        # Update points to bracket the minimum
        if x_new > x2:
            if f_new < f2:
                x1, x2 = x2, x_new
            else:
                x3 = x_new
        else:
            if f_new < f2:
                x3, x2 = x2, x_new
            else:
                x1 = x_new
                
        # Re-sort to maintain x1 < x2 < x3 is NOT strictly necessary if logic above is correct,
        # but let's be safe.
        pts = sorted([x1, x2, x3])
        x1, x2, x3 = pts[0], pts[1], pts[2]
        
    return x2, max_iter

def minimize_golden_section(f: Callable[[float], float], a: float, b: float, eps: float) -> tuple[float, int]:
    phi = (1 + 5**0.5) / 2
    resphi = 2 - phi
    
    x1 = a + resphi * (b - a)
    x2 = b - resphi * (b - a)
    f1, f2 = f(x1), f(x2)
    
    iters = 2
    while abs(b - a) > eps:
        if f1 < f2:
            b = x2
            x2 = x1
            f2 = f1
            x1 = a + resphi * (b - a)
            f1 = f(x1)
        else:
            a = x1
            x1 = x2
            f1 = f2
            x2 = b - resphi * (b - a)
            f2 = f(x2)
        iters += 1
    return (a + b) / 2, iters


