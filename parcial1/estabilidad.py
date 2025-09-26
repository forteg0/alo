import numpy as np
from scipy.linalg import norm, inv

def matrix_norm(matrix):
    return np.max(np.sum(np.abs(matrix), axis=0))

# Define la matriz ACA USE AMBAS MATRICES
#A = np.array( [[1, 0, 0], [4.50, 1, 0], [2.1, 0.86, 1]] )
A = np.array( [[5, -18, 14.1], [9.01, 4, 2.05] , [4.2, -18.9, 14.1]  ] )

# Imprime la matriz original
print("Matriz original (A):")
print(A)

# Calcula y muestra la norma de la matriz original
norm_A = matrix_norm(A)
print("\nNorma de la matriz original (||A||):", norm_A)

# Calcula la matriz inversa
A_inv = np.linalg.inv(A)
print("\nMatriz inversa de A:")
print(A_inv)

# Calcula y muestra la norma de la matriz inversa
norm_A_inv = matrix_norm(A_inv)
print("\nNorma de la matriz inversa (||A⁻¹||):", round(norm_A_inv,3))

# Calcula el número de condición de la matriz
cond_number = norm_A * norm_A_inv
print("\nNúmero de condición de la matriz (cond(A)):", cond_number)

# Trabajamos con 8 dígitos de precisión (t = 8)
t = 2
p = int(np.floor(np.log10(cond_number)))  # orden de magnitud del número de condición
significant_figures = max(0, t - p)
print("El valor de t es: ", t)
print("El valor de p es: ", p)
print("\nCantidad de cifras significativas:", significant_figures)
