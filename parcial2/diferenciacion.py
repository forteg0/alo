import numpy as np

def diferencia_progresiva(f, x, h):
    """Calcula la derivada usando diferencia progresiva (dos puntos)"""
    return (f(x + h) - f(x)) / h

def diferencia_regresiva(f, x, h):
    """Calcula la derivada usando diferencia regresiva (dos puntos)"""
    return (f(x) - f(x - h)) / h

def diferencia_centrada(f, x, h):
    """Calcula la derivada usando diferencia centrada (dos puntos)"""
    return (f(x + h) - f(x - h)) / (2 * h)

def tres_puntos_progresiva(f, x, h):
    """Calcula la derivada usando diferencia progresiva de tres puntos"""
    return (-3*f(x) + 4*f(x + h) - f(x + 2*h)) / (2*h)

def tres_puntos_regresiva(f, x, h):
    """Calcula la derivada usando diferencia regresiva de tres puntos"""
    return (3*f(x) - 4*f(x - h) + f(x - 2*h)) / (2*h)

def tres_puntos_centrada(f, x, h):
    """Calcula la derivada usando diferencia centrada de tres puntos"""
    return (f(x + h) - f(x - h)) / (2 * h)

def cinco_puntos_progresiva(f, x, h):
    """Calcula la derivada usando diferencia progresiva de cinco puntos"""
    return (-25*f(x) + 48*f(x + h) - 36*f(x + 2*h) + 16*f(x + 3*h) - 3*f(x + 4*h)) / (12*h)

def cinco_puntos_regresiva(f, x, h):
    """Calcula la derivada usando diferencia regresiva de cinco puntos"""
    return (25*f(x) - 48*f(x - h) + 36*f(x - 2*h) - 16*f(x - 3*h) + 3*f(x - 4*h)) / (12*h)

def cinco_puntos_centrada(f, x, h):
    """Calcula la derivada usando diferencia centrada de cinco puntos"""
    return (f(x - 2*h) - 8*f(x - h) + 8*f(x + h) - f(x + 2*h)) / (12*h)

# Ejemplo de uso
if __name__ == "__main__":
    #función
    f = lambda x: np.exp(x) * np.cos(x) 
    puntos = np.array([1, 2.693, 400, 1100, 2970])  
    h = 0.1  

    # Calcular derivadas en cada punto
    for x in puntos:
        print(f"En x = {x}:")
        print(f"Progresiva: {diferencia_progresiva(f, x, h)}")
        print(f"Regresiva: {diferencia_regresiva(f, x, h)}")
        print(f"Centrada: {diferencia_centrada(f, x, h)}")
        print(f"3 puntos progresiva: {tres_puntos_progresiva(f, x, h)}")
        print(f"3 puntos regresiva: {tres_puntos_regresiva(f, x, h)}")
        print(f"3 puntos centrada: {tres_puntos_centrada(f, x, h)}")
        print(f"5 puntos progresiva: {cinco_puntos_progresiva(f, x, h)}")
        print(f"5 puntos regresiva: {cinco_puntos_regresiva(f, x, h)}")
        print(f"5 puntos centrada: {cinco_puntos_centrada(f, x, h)}")
        print("---------")
