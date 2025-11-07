import math
from src.root_finding import FixedPointMethod

def g(x):
    return math.exp(-x)  # f(x) = e^{-x} - x

if __name__ == "__main__":
    print("Método del Punto Fijo - g(x) = e^{-x}")
    metodo = FixedPointMethod(g, x0=0.5, tol=1e-8)
    resultado = metodo.solve()
    print(resultado)
