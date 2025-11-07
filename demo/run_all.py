# demo/run_all.py
import math
from src.root_finding import (
    BisectionMethod, FalsePositionMethod, FixedPointMethod,
    NewtonRaphsonMethod, SecantMethod, BrentMethod
)

def f1(x):
    return x**2 - 4  # Raíz: x = 2 o -2

def f2(x):
    return math.exp(-x) - x  # Raíz ~ 0.56714329

def main():
    print("=== BISECTION on f1 (x^2 - 4) in [0,3] ===")
    b = BisectionMethod(f1, a=0.0, b=3.0, tol=1e-10, max_iter=100)
    r = b.solve()
    print(r)

    print("\n=== FALSE POSITION on f1 [0,3] ===")
    fp = FalsePositionMethod(f1, a=0.0, b=3.0, tol=1e-10, max_iter=100)
    r2 = fp.solve()
    print(r2)

    print("\n=== FIXED POINT on g(x) = e^{-x} (for f2) ===")
    g = lambda x: math.exp(-x)
    fp_m = FixedPointMethod(g, x0=0.5, tol=1e-10, max_iter=200)
    r3 = fp_m.solve()
    print(r3)

    print("\n=== NEWTON on f2 (numeric derivative) ===")
    newt = NewtonRaphsonMethod(f2, x0=0.5, tol=1e-12, max_iter=200)
    r4 = newt.solve()
    print(r4)

    print("\n=== SECANT on f2 (x0=0, x1=1) ===")
    sec = SecantMethod(f2, x0=0.0, x1=1.0, tol=1e-12, max_iter=200)
    r5 = sec.solve()
    print(r5)

    print("\n=== BRENT on f2 in [0,1] ===")
    try:
        br = BrentMethod(f2, a=0.0, b=1.0, tol=1e-12, max_iter=200)
        r6 = br.solve()
        print(r6)
    except Exception as e:
        print("Brent error:", e)
        print("Asegúrate de tener instalado scipy (pip install scipy).")

if __name__ == "__main__":
    main()
