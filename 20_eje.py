# Función que clasifica números en pares o impares
def clasificar(lista):
    dic = {"pares": [], "impares": []}
    for n in lista:
        if n % 2 == 0:
            dic["pares"].append(n)
        else:
            dic["impares"].append(n)
    return dic

numeros = [1,2,3,4,5,6,7,8,9,10]
print(clasificar(numeros))