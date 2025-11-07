import math
from src.root_finding import BrentMethod

def f(x):
    return math.exp(-x) - x

if __name__ == "__main__":
    print("Método de Brent - f(x) = e^{-x} - x en [0, 1]")
    metodo = BrentMethod(f, a=0, b=1, tol=1e-8)
    resultado = metodo.solve()
    print(resultado)
