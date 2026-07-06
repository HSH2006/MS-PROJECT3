import numpy as np
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss

def f(x):
    return x ** 2

def trapezoidal(func, a, b, n):
    x = np.linspace(a, b, n + 1)
    y = func(x)
    h = (b - a) / n
    return h * (y[0] / 2 + y[-1] / 2 + np.sum(y[1:-1]))

def simpson(func, a, b, n):
    if n % 2 == 1:
        n += 1
    x = np.linspace(a, b, n + 1)
    y = func(x)
    h = (b - a) / n
    return h / 3 * (y[0] + y[-1] + 4 * np.sum(y[1:-1:2]) + 2 * np.sum(y[2:-1:2]))

def gauss_legendre(func, a, b, n):
    nodes, weights = leggauss(n)
    x_mapped = 0.5 * (b - a) * nodes + 0.5 * (b + a)
    return 0.5 * (b - a) * np.sum(weights * func(x_mapped))

a, b = 0, 1
n = 100

trap_result = trapezoidal(f, a, b, n)
simpson_result = simpson(f, a, b, n)
gauss_result = gauss_legendre(f, a, b, 5)
exact_result, _ = quad(f, a, b)

print(f"Trapezoidal rule result:  {trap_result:.10f}")
print(f"Simpson rule result:      {simpson_result:.10f}")
print(f"Gauss-Legendre result:    {gauss_result:.10f}")
print(f"Reference (scipy quad):   {exact_result:.10f}")
print()
print(f"Trapezoidal error: {abs(trap_result - exact_result):.2e}")
print(f"Simpson error:     {abs(simpson_result - exact_result):.2e}")
print(f"Gauss error:       {abs(gauss_result - exact_result):.2e}")
