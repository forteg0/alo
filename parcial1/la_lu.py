# type: ignore
import numpy as np

def decomposicion(A):
    # Obtiene la dimensión de la matriz A
    n = len(A)
    # Crea matrices L y U llenas de ceros
    L = np.zeros((n, n))
    U = np.zeros((n, n))

    # Proceso iterativo para descomponer A en L*U
    for i in range(n):
        # La diagonal de L siempre es 1 por definición de la descomposición LU
        L[i][i] = 1

        # Cálculo de la matriz U
        # Se calculan los elementos por encima y en la diagonal
        for j in range(i, n):
            suma = 0
            # Suma de productos L*U previos
            for k in range(i):
                suma += L[i][k] * U[k][j]
            # El elemento de U es la diferencia entre A y la suma acumulada
            U[i][j] = A[i][j] - suma

        # Cálculo de la matriz L
        # Se calculan solo los elementos por debajo de la diagonal
        for j in range(i + 1, n):
            suma = 0
            # Suma de productos L*U previos
            for k in range(i):
                suma += L[j][k] * U[k][i]
            # El elemento de L es la diferencia entre A y la suma, dividido por el pivote
            L[j][i] = (A[j][i] - suma) / U[i][i]

    return L, U

def resolver_lu(A, b):
    n = len(A)
    L, U = decomposicion(A)

    # Mostrar matrices L y U
    print("\nMatriz L:")
    print(L)
    print("\nMatriz U:")
    print(U)

    # Primera etapa: Resolver Ly = b
    y = np.zeros(n)
    for i in range(n):
        suma = 0
        for j in range(i):
            suma += L[i][j] * y[j]
        y[i] = b[i] - suma

    print("\nVector y:")
    print(y,'\n')

    # Segunda etapa: Resolver Ux = y
    x = np.zeros(n)
    for i in range(n-1, -1, -1):
        suma = 0
        for j in range(i+1, n):
            suma += U[i][j] * x[j]
        x[i] = (y[i] - suma) / U[i][i]

    return x

# Sistema de ejemplo:
# Matriz de incogntas
matriz = [
    [5, -18, 14],
    [9.01, 4, 2.05],
    [4.2, -18.9, 14.1]]


# Matriz de resultados
matriz_resultados = [12, 4.2, 12.9]

solucion = resolver_lu(matriz, matriz_resultados)
print("La solución del sistema es:")
for i in range(len(solucion)):
    print(f"x{i+1} = {solucion[i]:.6f}")
