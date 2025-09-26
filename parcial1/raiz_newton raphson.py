import numpy as np

def newton_raphson(f, df, x0, tol=1e-3, max_iter=100):
    for i in range(max_iter):
        fx = f(x0)
        dfx = df(x0)
        
        if abs(dfx) < 1e-10:
            print("Derivada demasiado pequeña, posible división por cero.")
            return None
        
        x1 = x0 - fx / dfx
        
        if abs(x1 - x0) < tol:
            return x1
        
        x0 = x1
    
    print("No se encontró una raíz en el número máximo de iteraciones.")
    return None

# Ejemplo de uso:
def f(x):
    return np.cos(x) *np.exp(0.7 * x) #f 
def df(x):
    return -np.exp(0.7 * x) * np.sin(x) + 0.7*np.exp(0.7 * x) * np.cos(x) # Derivada de f

raiz = newton_raphson(f, df, x0=4.71)
print("Raíz encontrada (Newton-Raphson):", raiz)
