import numpy as np

# Definición de la función de la EDO
def f(t, y):
    return np.exp(0.8 * t) - 0.5 * y

# Parámetros del problema
a = 0        # t inicial
b = 4        # t final
y0 = 2       # y(a)
n = 40       # cantidad de pasos
h = (b - a) / n  # tamaño de paso
t_values = np.linspace(a, b, n + 1)  # vector de t

# Inicializar listas con los valores iniciales
y_euler = [y0]
y_heun = [y0]
y_rk2 = [y0]
y_rk3 = [y0]
y_rk4 = [y0]

# Métodos iterativos paso a paso
for i in range(n):
    t = t_values[i]

    # ---------- Euler ----------
    ye = y_euler[-1] + h * f(t, y_euler[-1])
    y_euler.append(ye)

    # ---------- Heun ----------
    yh = y_heun[-1]
    k1 = f(t, yh)
    k2 = f(t + h, yh + h * k1)
    yh = yh + (h / 2) * (k1 + k2)
    y_heun.append(yh)

    # ---------- RK2 ----------
    yr2 = y_rk2[-1]
    k1 = h * f(t, yr2)
    k2 = h * f(t + h, yr2 + k1)
    yr2 = yr2 + 0.5 * (k1 + k2)
    y_rk2.append(yr2)

    # ---------- RK3 ----------
    yr3 = y_rk3[-1]
    k1 = h * f(t, yr3)
    k2 = h * f(t + h / 2, yr3 + k1 / 2)
    k3 = h * f(t + h, yr3 + k2)
    yr3 = yr3 + (k1 + 4 * k2 + k3) / 6
    y_rk3.append(yr3)

    # ---------- RK4 ----------
    yr4 = y_rk4[-1]
    k1 = h * f(t, yr4)
    k2 = h * f(t + h / 2, yr4 + k1 / 2)
    k3 = h * f(t + h / 2, yr4 + k2 / 2)
    k4 = h * f(t + h, yr4 + k3)
    yr4 = yr4 + (k1 + 2 * k2 + 2 * k3 + k4) / 6
    y_rk4.append(yr4)

# ---------------------------
# Mostrar resultados en tabla
# ---------------------------
print(f"{'xi':>6} {'Euler':>12} {'Heun':>12} {'RK2':>12} {'RK3':>12} {'RK4':>12}")
print("-" * 66)
for i in range(n + 1):
    xi = t_values[i]
    print(f"{xi:6.2f} {y_euler[i]:12.6f} {y_heun[i]:12.6f} {y_rk2[i]:12.6f} {y_rk3[i]:12.6f} {y_rk4[i]:12.6f}")
