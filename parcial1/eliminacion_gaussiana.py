
def eliminacion_gaussiana(matriz, vector_b):
    n = len(matriz)
    # Crear una copia de la matriz y el vector b para no modificar los originales
    matriz_aumentada = [fila[:] for fila in matriz]
    b = vector_b[:]

    print("\nEstado inicial:")
    print("Matriz aumentada:")
    for i in range(n):
        print(f"{matriz_aumentada[i]} | {b[i]}")

    # Eliminación hacia adelante
    for i in range(n):
        print(f"\nPaso {i+1}:")
        # Encontrar el pivote
        pivote = matriz_aumentada[i][i]
        print(f"Pivote: {pivote}")


        # Verificar si el pivote es cero
        if abs(pivote) < 1e-10:
            raise ValueError("El pivote es cero. La matriz puede ser singular.")

        # Eliminación para las filas debajo del pivote
        for j in range(i + 1, n):
            factor = matriz_aumentada[j][i] / pivote
            print(f"Factor de eliminación para fila {j+1}: {factor}")
            b[j] -= factor * b[i]

            for k in range(i, n):
                matriz_aumentada[j][k] -= factor * matriz_aumentada[i][k]

        for r in range(n):
            print(f"{matriz_aumentada[r]} | {b[r]}")

    # Sustitución hacia atrás
    x = [0] * n
    print("\nSustitución hacia atrás:")
    for i in range(n-1, -1, -1):
        print(f"\nPaso {n-i}:")
        suma = sum(matriz_aumentada[i][j] * x[j] for j in range(i+1, n))
        x[i] = (b[i] - suma) / matriz_aumentada[i][i]
        for r in range(n):
            print(f"{matriz_aumentada[r]} | {b[r]}")
        print(f"Valores de x calculados hasta ahora:")
        for idx, val in enumerate(x):
            if val != 0:
                print(f"x{idx+1} = {val}")

    return x

# Valores de la matriz

# Matriz de incogntas
matriz = [
    [5, -18, 14],
    [9.01, 4, 2.05],
    [4.2, -18.9, 14.1]
]

# Matriz de resultados
matriz_resultados = [12, 4.2, 12.9]

solucion = eliminacion_gaussiana(matriz, matriz_resultados)

print('\n-------------------------\n')
print("La solución del sistema es:")
for i, valor in enumerate(solucion):
    print(f"x{i+1} = {valor} ")


#alo
#camvio
#alo
#ao
#aloal