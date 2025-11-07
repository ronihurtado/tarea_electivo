import math
from src.root_finding import NewtonRaphsonMethod

def f(x):
    return math.exp(-x) - x

if __name__ == "__main__":
    print("Método de Newton-Raphson - f(x) = e^{-x} - x")
    metodo = NewtonRaphsonMethod(f, x0=0.5, tol=1e-8)
    resultado = metodo.solve()
    print(resultado)
