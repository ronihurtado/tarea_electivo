import math
from src.root_finding import BisectionMethod

def f(x):
    return x**2 - 4  # raíz en x = 2

if __name__ == "__main__":
    print("Método de Bisección - f(x) = x² - 4 en [0, 3]")
    metodo = BisectionMethod(f, a=0, b=3, tol=1e-8)
    resultado = metodo.solve()
    print(resultado)
