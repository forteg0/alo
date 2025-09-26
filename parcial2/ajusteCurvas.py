import numpy as np
from scipy.optimize import curve_fit
from scipy.interpolate import CubicSpline

# 1. Regresión Lineal por Mínimos Cuadrados
def regresion_lineal_minimos_cuadrados(x, y):
    n = len(x)
    sum_x = np.sum(x)
    sum_y = np.sum(y)
    sum_xy = np.sum(x * y)
    sum_x2 = np.sum(x ** 2)
    m = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x ** 2)
    c = (sum_y - m * sum_x) / n
    return m, c

# 2. Modelos No Lineales (con linealización)
def ajuste_exponencial(x, y):
    ln_y = np.log(y)
    m, c = regresion_lineal_minimos_cuadrados(x, ln_y)
    a = np.exp(c)
    b = m
    return a, b

def ajuste_potencial(x, y):
    log_x = np.log(x)
    log_y = np.log(y)
    m, c = regresion_lineal_minimos_cuadrados(log_x, log_y)
    a = np.exp(c)
    b = m
    return a, b

def modelo_crecimiento(x, a, b, c):
    return a / (1 + b * np.exp(-c * x))

def ajuste_crecimiento(x, y):
    popt, _ = curve_fit(modelo_crecimiento, x, y, maxfev=10000)
    return popt

# 1. Interpolación Polinomial de Newton
def newton_interpolation(x, y):
    n = len(x)
    coef = np.zeros([n, n])
    coef[:,0] = y
    for j in range(1, n):
        for i in range(n - j):
            coef[i][j] = (coef[i+1][j-1] - coef[i][j-1]) / (x[i+j] - x[i])
    return coef[0, :]

def coeficientes_polinomio_newton(x, coef):
    n = len(coef)
    poly = np.poly1d(0)
    for i in range(n):
        term = np.poly1d(1)
        for j in range(i):
            term *= np.poly1d([1, -x[j]])
        term *= coef[i]
        poly += term
    return poly

def coeficientes_lagrange(x, y):
    n = len(x)
    poly = np.poly1d(0)
    for i in range(n):
        term = np.poly1d(y[i])
        for j in range(n):
            if i != j:
                term *= np.poly1d([1, -x[j]]) / (x[i] - x[j])
        poly += term
    return poly



def trazadora_cubica_expandida(x, y):
    # Crear spline cúbica con condiciones 'natural'
    spline = CubicSpline(x, y, bc_type='natural')
    coefs_expandidos = []
    
    # Expandir cada tramo S_i(x)
    for i in range(len(x) - 1):
        # Coeficientes de spline en el intervalo [x_i, x_(i+1)]
        a = spline.c[0, i]  # término constante
        b = spline.c[1, i]  # término lineal
        c = spline.c[2, i]  # término cuadrático
        d = spline.c[3, i]  # término cúbico
        x_i = x[i]

        # Expandir el polinomio S_i(x) = a + b*(x - x_i) + c*(x - x_i)^2 + d*(x - x_i)^3
        # Construimos cada término del polinomio expandido manualmente
        const_term = a - b * x_i + c * x_i**2 - d * x_i**3
        linear_term = b - 2 * c * x_i + 3 * d * x_i**2
        quadratic_term = c - 3 * d * x_i
        cubic_term = d

        # Guardamos los coeficientes en el orden correcto (constante, lineal, cuadrático, cúbico)
        coefs_expandidos.append([const_term, linear_term, quadratic_term, cubic_term])

    return coefs_expandidos

if __name__ == "__main__":
    x = np.array([ 0, 0.5 , 1, 1.5])
    y = np.array([1, 1.2453, 1.088, 0.2021])

    # Regresión Lineal
    #m, c = regresion_lineal_minimos_cuadrados(x, y)
    #print(f"Regresión Lineal: Pendiente = {m:.4f}, Intersección = {c:.4f}")

    # Ajuste No Lineal
    #a_exp, b_exp = ajuste_exponencial(x, y)
    #print(f"Modelo Exponencial: Y = {a_exp:.4f} e^{b_exp:.4f}")

    #a_pot, b_pot = ajuste_potencial(x, y)
    #print(f"Modelo Potencial: Y = {a_pot:.4f} X^{b_pot:.4f}")

    #a_crec, b_crec, c_crec = ajuste_crecimiento(x, y)
    #print(f"Modelo de Crecimiento: a = {a_crec:.4f}, b = {b_crec:.4f}, c = {c_crec:.4f}")

    # Coeficientes del Polinomio de Newton
    coef_newton = newton_interpolation(x, y)
    poly_newton = coeficientes_polinomio_newton(x, coef_newton)
    print(f"Polinomio de Newton: {poly_newton}")

    # Coeficientes del Polinomio de Lagrange
    poly_lagrange = coeficientes_lagrange(x, y)
    print(f"Polinomio de Lagrange: {poly_lagrange}")

         # Obtener los polinomios expandidos para cada intervalo
    trazadoras_expandidas = trazadora_cubica_expandida(x, y)
    # Mostrar los resultados expandidos para cada tramo
    for i, coef in enumerate(trazadoras_expandidas):
        print(f"S{i+1}(x) = {coef[0]:.4f} + {coef[1]:.4f}*x + {coef[2]:.4f}*x^2 + {coef[3]:.4f}*x^3")
    
