# Función que separa positivos y negativos en listas
def separar(lista):
    dic = {"positivos": [], "negativos": []}
    for n in lista:
        if n >= 0:
            dic["positivos"].append(n)
        else:
            dic["negativos"].append(n)
    return dic

numeros = [10, -5, 3, -8, 0, 12, -1]
print(separar(numeros))