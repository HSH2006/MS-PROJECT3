import numpy as np
import sympy as sp
from scipy.interpolate import CubicSpline
import matplotlib.pyplot as plt

x_vals = np.array([1, 2, 3, 4, 5, 6])
y_vals = np.array([1, 3, 5, 8, 5, 2])

x = sp.symbols('x')

def lagrange_polynomial(xs, ys):
    n = len(xs)
    poly = 0
    for i in range(n):
        term = ys[i]
        for j in range(n):
            if j != i:
                term *= (x - xs[j]) / (xs[i] - xs[j])
        poly += term
    return sp.expand(poly)

lagrange_expr = lagrange_polynomial(x_vals, y_vals)
print("Lagrange interpolation polynomial:")
sp.pprint(lagrange_expr)

lagrange_func = sp.lambdify(x, lagrange_expr, 'numpy')

cs = CubicSpline(x_vals, y_vals)

print("\nCubic spline piecewise coefficients (a + b*dx + c*dx^2 + d*dx^3 per interval):")
for i in range(len(x_vals) - 1):
    a, b, c, d = cs.c[3, i], cs.c[2, i], cs.c[1, i], cs.c[0, i]
    print(f"Interval [{x_vals[i]}, {x_vals[i+1]}]: "
          f"{a:.4f} + {b:.4f}*(x-{x_vals[i]}) + {c:.4f}*(x-{x_vals[i]})^2 + {d:.4f}*(x-{x_vals[i]})^3")

x_dense = np.linspace(x_vals.min(), x_vals.max(), 400)
y_lagrange = lagrange_func(x_dense)
y_spline = cs(x_dense)

plt.figure(figsize=(8, 5))
plt.plot(x_dense, y_lagrange, label='Lagrange interpolation', color='tab:blue')
plt.plot(x_dense, y_spline, label='Cubic spline interpolation', color='tab:orange')
plt.scatter(x_vals, y_vals, color='black', zorder=5, label='Data points')
plt.xlabel('x')
plt.ylabel('y')
plt.title('Lagrange vs Cubic Spline Interpolation')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig('interpolation_plot.png', dpi=150)
print("\nPlot saved as interpolation_plot.png")
