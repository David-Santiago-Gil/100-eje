# Función que calcula factorial usando ciclo
def factorial(n):
    resultado = 1
    for i in range(1, n+1):
        resultado *= i
    return resultado

print("Factorial de 5 =", factorial(5))