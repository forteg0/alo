import numpy as np

# definicion de la función
def f(x):
    return np.cos(x) *np.exp(0.7 * x)
def metodo_biseccion(f, a, b, tol, max_iter=100):
    if f(a) * f(b) >= 0:
        raise ValueError("f(a) y f(b) deben tener signos opuestos")

    iteracion = 1
    error = abs(b - a) / 2 #calculo del error 

    print(f"{'a':<10} {'b':<10} {'c':<10} {'f(a)':<10} {'f(c)':<10} {'f(a)*f(c)':<15} {'|E|':<10}")
    
    while error > tol and iteracion <= max_iter: # mientras el error no sea menor a la tolerancia que yo ingrese ni tampoco nos hayamos excedido de mas de 100 iteraciones
        c = (a + b) / 2 # Punto medio
        fa = f(a) # reemplazamos x por a
        fc = f(c) # idem con c

        # Mostrar los resultados
        print(f"{a:<10.4f} {b:<10.4f} {c:<10.4f} {fa:<10.4f} {fc:<10.4f} {fa * fc:<15.4f} {error:<10.4f}")
        # Actualizamos los límites para la siguiente iteración
        if fa * fc < 0: #aca preguntamos cual de las dos f es mas grande y asignamos valores segun el resultado
            b = c
        else:
            a = c

        # Calculamos el nuevo error |b - a| / 2
        error = abs(b - a) / 2
        iteracion += 1

    # Mostrar la última iteración donde el error es menor o igual a la tolerancia
    # este bloque de codigo es para que cuando cumplamos la tolerancia
    # el programa permita una ultima iteracion.
    if error <= tol:
        c = (a + b) / 2
        fa = f(a)
        fc = f(c)
        print(f"{a:<10.4f} {b:<10.4f} {c:<10.4f} {fa:<10.4f} {fc:<10.4f} {fa * fc:<15.4f} {error:<10.4f}")
    
    return c
#datos
a = 2
b = 5
tolerancia = 0.001

raiz = metodo_biseccion(f, a, b, tolerancia) #aca se llama a la funcion
print(f"\nLa raíz encontrada es aproximadamente: {raiz:.4f}")
