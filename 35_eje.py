# Función que revisa si un número es primo
def es_primo(n):
    if n < 2: return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

numeros = [2,3,4,5,6,7,8,9,10]

# Diccionario con dos listas
resultado = {"primos": [], "compuestos": []}

for n in numeros:
    if es_primo(n):
        resultado["primos"].append(n)
    else:
        resultado["compuestos"].append(n)

print(resultado)