import numpy as np

def f(x):
    return np.exp(x) * np.sin(5*x)  # función

a = 0  # Límite inferior
b = 2 * np.pi  # Límite superior

# Definimos el número de subintervalos
n = 12  # Puedes cambiar esto para ver más pasos
h = (b - a) / n  # Ancho de cada subintervalo

# Método de los trapecios
def metodo_trapecios(a, b, n):
    h = (b - a) / n
    integral = 0.5 * (f(a) + f(b))  # Inicializamos con los extremos

    print("Método de los Trapecios:")
    for i in range(1, n):
        x_i = a + i * h
        integral += f(x_i)
        print(f"Paso {i}: x_{i} = {x_i:.4f}, f(x_{i}) = {f(x_i):.4f}, Suma parcial = {integral:.4f}")

    integral *= h
    print(f"Integral usando el método de los trapecios: {integral:.6f}\n")
    return integral

# Método de Simpson
def metodo_simpson(a, b, n):
    if n % 2 == 1:  # Aseguramos que n sea par
        n += 1
        print("Ajustando n a un número par:", n)

    h = (b - a) / n
    integral = f(a) + f(b)  # Inicializamos con los extremos
    print("Método de Simpson:")

    # Sumamos los términos de Simpson
    for i in range(1, n):
        x_i = a + i * h
        if i % 2 == 0:
            coeficiente = 2
        else:
            coeficiente = 4
        integral += coeficiente * f(x_i)
        print(f"Paso {i}: x_{i} = {x_i:.5f}, f(x_{i}) = {f(x_i):.5f}, Coeficiente = {coeficiente}, Suma parcial = {integral:.5f}")

    integral *= h / 3
    print(f"Integral usando el método de Simpson: {integral:.5f}")

# Ejecutamos los métodos
metodo_trapecios(a, b, n)
metodo_simpson(a, b, n)
