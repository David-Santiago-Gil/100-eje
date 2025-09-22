# Función que determina si un número es primo
def es_primo(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5)+1):  # Algoritmo de prueba de divisibilidad
        if num % i == 0:
            return False
    return True

# Lista de números a verificar
numeros = [3, 4, 7, 10, 13, 15]

# Diccionario que guarda True/False si es primo
resultado = {n: es_primo(n) for n in numeros}
print(resultado)