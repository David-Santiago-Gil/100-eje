# Función que verifica si un número es primo
def es_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

numeros = [2,3,4,5,15,17]

# Diccionario de resultados
print({n: es_primo(n) for n in numeros})