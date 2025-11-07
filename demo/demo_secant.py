import math
from src.root_finding import SecantMethod

def f(x):
    return math.exp(-x) - x

if __name__ == "__main__":
    print("Método de la Secante - f(x) = e^{-x} - x")
    metodo = SecantMethod(f, x0=0, x1=1, tol=1e-8)
    resultado = metodo.solve()
    print(resultado)
