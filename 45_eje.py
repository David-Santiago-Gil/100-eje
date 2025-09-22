# Función que cuenta pares e impares
def contar(lista):
    pares = sum(1 for n in lista if n%2==0)
    impares = len(lista)-pares
    return {"pares": pares, "impares": impares}

numeros = [1,2,3,4,5,6,7,8]
print(contar(numeros))