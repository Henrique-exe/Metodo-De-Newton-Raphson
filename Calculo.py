import math


def f(h):
    return math.pi * h**2 * (3 - h) - 5


def df(h):
    return 6 * math.pi * h - 3 * math.pi * (h**2)


def bisection(a, b, tol=1e-4, max_iter=100):
    """Implementação do Método da Bisseção"""
    fa = f(a)
    fb = f(b)
    if fa * fb > 0:
        raise ValueError("O intervalo inicial [a, b] não contém uma raiz.")

    it = 0
    while it < max_iter:
        it += 1
        c = (a + b) / 2.0
        fc = f(c)
        error_estimate = (b - a) / 2.0

        if error_estimate < tol:
            return c, it, error_estimate

        if fa * fc < 0:
            b = c
        else:
            a = c
            fa = fc

    return c, it, error_estimate


def newton_raphson(x0, tol=1e-4, max_iter=100):
    """Implementação do Método de Newton-Raphson (Método Aberto)"""
    x = x0
    it = 0
    while it < max_iter:
        it += 1
        fx = f(x)
        dfx = df(x)

        if abs(dfx) < 1e-12:
            raise ZeroDivisionError(
                "Derivada nula. O método falhou em convergir.")

        x_new = x - fx / dfx
        error_estimate = abs(x_new - x)

        if error_estimate < tol:
            return x_new, it, error_estimate

        x = x_new

    return x, it, error_estimate


if __name__ == "__main__":
    tolerancia = 1e-4

    root_bis, it_bis, err_bis = bisection(1.0, 3.0, tolerancia)

    root_nr, it_nr, err_nr = newton_raphson(2.5, tolerancia)

    print("-" * 40)
    print("MÉTODO DA BISSEÇÃO")
    print(f"Raiz aproximada: {root_bis:.6f} m")
    print(f"Iterações: {it_bis}")
    print(f"Erro final: {err_bis:.6e}")
    print("-" * 40)

    print("MÉTODO DE NEWTON-RAPHSON")
    print(f"Raiz aproximada: {root_nr:.6f} m")
    print(f"Iterações: {it_nr}")
    print(f"Erro final: {err_nr:.6e}")
    print("-" * 40)
