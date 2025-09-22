# Función para calcular factorial
def factorial(n):
    resultado = 1
    for i in range(1, n+1):
        resultado *= i
    return resultado

# Lista de números
numeros = [3, 5, 7]

# Diccionario con resultados
factoriales = {n: factorial(n) for n in numeros}
print(factoriales)