from typing import Callable, List, Optional
import math

try:
    from scipy import optimize
    _has_scipy = True
except Exception:
    _has_scipy = False


class RootFindingResult:
    def __init__(self, root: float, iterations: int, converged: bool, history: List[float]):
        self.root = root
        self.iterations = iterations
        self.converged = converged
        self.history = history

    def __repr__(self):
        return f"RootFindingResult(root={self.root}, iterations={self.iterations}, converged={self.converged})"


class RootFindingMethod:
    def __init__(self, f: Callable[[float], float], tol: float = 1e-8, max_iter: int = 100):
        self.f = f
        self.tol = tol
        self.max_iter = max_iter

    def solve(self) -> RootFindingResult:
        raise NotImplementedError("Must implement solve() in subclass")

# Métodos de bracketing

class BisectionMethod(RootFindingMethod):
    def __init__(self, f: Callable[[float], float], a: float, b: float, tol: float = 1e-8, max_iter: int = 100):
        super().__init__(f, tol, max_iter)
        self.a = a
        self.b = b

    def solve(self) -> RootFindingResult:
        fa = self.f(self.a)
        fb = self.f(self.b)
        history = []
        if fa * fb > 0:
            return RootFindingResult(root=float('nan'), iterations=0, converged=False, history=history)
        a, b = self.a, self.b
        for k in range(1, self.max_iter + 1):
            c = 0.5 * (a + b)
            fc = self.f(c)
            history.append(c)
            if abs(fc) < self.tol or abs(b - a) / 2 < self.tol:
                return RootFindingResult(root=c, iterations=k, converged=True, history=history)
            if fa * fc < 0:
                b = c
                fb = fc
            else:
                a = c
                fa = fc
        return RootFindingResult(root=c, iterations=self.max_iter, converged=False, history=history)


class FalsePositionMethod(RootFindingMethod):
    def __init__(self, f: Callable[[float], float], a: float, b: float, tol: float = 1e-8, max_iter: int = 100):
        super().__init__(f, tol, max_iter)
        self.a = a
        self.b = b

    def solve(self) -> RootFindingResult:
        a, b = self.a, self.b
        fa = self.f(a)
        fb = self.f(b)
        history = []
        if fa * fb > 0:
            return RootFindingResult(root=float('nan'), iterations=0, converged=False, history=history)
        c = a
        for k in range(1, self.max_iter + 1):
            c = (a * fb - b * fa) / (fb - fa)
            fc = self.f(c)
            history.append(c)
            if abs(fc) < self.tol:
                return RootFindingResult(root=c, iterations=k, converged=True, history=history)
            if fa * fc < 0:
                b = c
                fb = fc
            else:
                a = c
                fa = fc
            if abs(b - a) < self.tol:
                return RootFindingResult(root=c, iterations=k, converged=True, history=history)
        return RootFindingResult(root=c, iterations=self.max_iter, converged=False, history=history)

# Métodos abiertos

class FixedPointMethod(RootFindingMethod):
    def __init__(self, g: Callable[[float], float], x0: float, tol: float = 1e-8, max_iter: int = 100):
        super().__init__(f=None, tol=tol, max_iter=max_iter)
        self.g = g
        self.x0 = x0

    def solve(self) -> RootFindingResult:
        x = self.x0
        history = [x]
        for k in range(1, self.max_iter + 1):
            x_new = self.g(x)
            history.append(x_new)
            if abs(x_new - x) < self.tol:
                return RootFindingResult(root=x_new, iterations=k, converged=True, history=history)
            x = x_new
        return RootFindingResult(root=x, iterations=self.max_iter, converged=False, history=history)


class NewtonRaphsonMethod(RootFindingMethod):
    def __init__(self, f: Callable[[float], float], df: Optional[Callable[[float], float]] = None, x0: float = 0.0,
                 tol: float = 1e-8, max_iter: int = 100):
        super().__init__(f, tol, max_iter)
        self.df = df
        self.x0 = x0

    def _approx_df(self, x: float, h: float = 1e-6) -> float:
        return (self.f(x + h) - self.f(x - h)) / (2 * h)

    def solve(self) -> RootFindingResult:
        x = self.x0
        history = [x]
        for k in range(1, self.max_iter + 1):
            if self.df is not None:
                dfx = self.df(x)
            else:
                dfx = self._approx_df(x)
            if dfx == 0:
                return RootFindingResult(root=x, iterations=k - 1, converged=False, history=history)
            x_new = x - self.f(x) / dfx
            history.append(x_new)
            if abs(x_new - x) < self.tol:
                return RootFindingResult(root=x_new, iterations=k, converged=True, history=history)
            x = x_new
        return RootFindingResult(root=x, iterations=self.max_iter, converged=False, history=history)


class SecantMethod(RootFindingMethod):
    def __init__(self, f: Callable[[float], float], x0: float, x1: float, tol: float = 1e-8, max_iter: int = 100):
        super().__init__(f, tol, max_iter)
        self.x0 = x0
        self.x1 = x1

    def solve(self) -> RootFindingResult:
        x0, x1 = self.x0, self.x1
        f0 = self.f(x0)
        f1 = self.f(x1)
        history = [x0, x1]
        for k in range(1, self.max_iter + 1):
            if (f1 - f0) == 0:
                return RootFindingResult(root=x1, iterations=k - 1, converged=False, history=history)
            x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
            history.append(x2)
            if abs(x2 - x1) < self.tol:
                return RootFindingResult(root=x2, iterations=k, converged=True, history=history)
            x0, f0 = x1, f1
            x1, f1 = x2, self.f(x2)
        return RootFindingResult(root=x2, iterations=self.max_iter, converged=False, history=history)


class BrentMethod(RootFindingMethod):
    def __init__(self, f: Callable[[float], float], a: float, b: float, tol: float = 1e-8, max_iter: int = 100):
        super().__init__(f, tol, max_iter)
        self.a = a
        self.b = b

    def solve(self) -> RootFindingResult:
        if not _has_scipy:
            raise RuntimeError("scipy is required for the BrentMethod. Install with `pip install scipy`.")
        history = []
        try:
            root = optimize.brentq(self.f, self.a, self.b, xtol=self.tol, maxiter=self.max_iter, full_output=False)
            return RootFindingResult(root=root, iterations=0, converged=True, history=history)
        except Exception:
            return RootFindingResult(root=float('nan'), iterations=0, converged=False, history=history)
