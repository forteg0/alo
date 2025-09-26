import numpy as np

# Definimos la función g(x) que queremos que cumpla g(x) = x
def g(x):
    return np.cbrt(-0.246 / 0.448 * x**2 + 1.084 / 0.448 * x + 1.079 / 0.448) # Esta es la función transformada

# Método de Punto Fijo
def metodo_punto_fijo(g, x0, tol, max_iter=100):
    print(f"{'i':<3} {'xi':<10} {'g(xi)':<10} {'|E|':<10}")
    print("-" * 40)

    for i in range(max_iter):
        x1 = g(x0)
        error = abs(x1 - x0)

        # Imprimimos los valores de la iteración
        print(f"{i:<3} {x0:<10.4f} {x1:<10.4f} {error:<10.4f}")

        # Verificamos si el error es menor que la tolerancia
        if error < tol:
            print(f"\nRaíz aproximada encontrada en x = {x1:.4f} con tolerancia {tol}")
            return x1
        
        # Actualizamos el valor de x0 para la siguiente iteración
        x0 = x1

    print("No se encontró la raíz dentro del número máximo de iteraciones.")
    return None

# Parámetros iniciales
x0 = 1.1  # Valor inicial
tol = 1e-3  # Tolerancia

# Ejecutamos el método de Punto Fijo
raiz_punto_fijo = metodo_punto_fijo(g, x0, tol)