import numpy as np

def secante(f, x0, x1, tol=1e-3, max_iter=100):
    for i in range(max_iter):
        fx0, fx1 = f(x0), f(x1)
        
        if abs(fx1 - fx0) < 1e-10:
            print("Diferencia demasiado pequeña, posible división por cero.")
            return None
        
        x2 = x1 - fx1 * (x1 - x0) / (fx1 - fx0)
        
        if abs(x2 - x1) < tol:
            return x2
        
        x0, x1 = x1, x2
    
    print("No se encontró una raíz en el número máximo de iteraciones.")
    return None

# Ejemplo de uso:
def f(x):
    return 3*(np.exp(x) * x**2 + 2*x*np.exp(x)) # f

raiz_secante = secante(f, x0= -5 , x1=-0.1)
print("Raíz encontrada (Secante):", raiz_secante)