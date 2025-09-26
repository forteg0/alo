import numpy as np

def gauss_seidel(A, b, x0=None, tol=1e-4, max_iter=100):
    n = len(b)
    x = np.zeros_like(b) if x0 is None else np.array(x0, dtype=float)
    
    for _ in range(max_iter):
        x_new = np.copy(x)
        
        for i in range(n):
            sum1 = np.dot(A[i, :i], x_new[:i])
            sum2 = np.dot(A[i, i+1:], x[i+1:])
            x_new[i] = (b[i] - sum1 - sum2) / A[i, i]
        
        if np.linalg.norm(x_new - x, ord=np.inf) < tol:
            return x_new
        
        x = x_new
    
    print("No se encontró solución en el número máximo de iteraciones.")
    return x

# Ejemplo de uso:
A = np.array([[5, -18, 14],
              [9.01, 4, 2.05],
              [4.2, -18.9, 14.1],], dtype=float)

b = np.array([8, -10, -15], dtype=float)

sol = gauss_seidel(A, b)
print("Solución encontrada:", sol)
