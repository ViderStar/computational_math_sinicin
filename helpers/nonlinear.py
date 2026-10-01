from __future__ import annotations
from typing import Callable

def solve_wegstein(f: Callable[[float], float], x_start: float, eps: float, max_iter: int) -> tuple[float, int, list[float]]:
    """Wegstein's method for solving f(x)=0, transformed to x = phi(x).
    Actually, Wegstein is for fixed point iteration x = g(x).
    We use g(x) = x + alpha*f(x) or similar.
    """
    # Simple transformation: x = x - f(x)/(some estimate of f')
    # Or just use the standard fixed-point form if available.
    # The book says: x_k+1 = phi(x_k). Wegstein accelerates this.
    
    def phi(x: float) -> float:
        return x - f(x) / 10.0 # Heuristic for this specific function range

    x0 = x_start
    x1 = phi(x0)
    history = [x0, x1]
    
    for k in range(2, max_iter):
        # Wegstein formula:
        # w = (phi(x_k-1) - phi(x_k-2)) / (x_k-1 - x_k-2)
        # q = w / (w - 1)
        # x_k = q*x_k-1 + (1-q)*phi(x_k-1)
        
        x_prev = history[-1]
        x_prev2 = history[-2]
        
        phi_prev = phi(x_prev)
        phi_prev2 = phi(x_prev2)
        
        w = (phi_prev - phi_prev2) / (x_prev - x_prev2)
        if abs(w - 1.0) < 1e-12:
            x_next = phi_prev
        else:
            q = w / (w - 1.0)
            x_next = q * x_prev + (1.0 - q) * phi_prev
            
        history.append(x_next)
        if abs(x_next - x_prev) < eps:
            return x_next, k, history
            
    return history[-1], max_iter, history

def solve_newton(f: Callable[[float], float], df: Callable[[float], float], x0: float, eps: float, max_iter: int) -> tuple[float, int]:
    x = x0
    for i in range(max_iter):
        dx = f(x) / df(x)
        x -= dx
        if abs(dx) < eps:
            return x, i
    return x, max_iter





