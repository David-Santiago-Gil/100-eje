# Función que genera los cuadrados de los números de una lista
def cuadrados(lista):
    return [(n, n**2) for n in lista]

numeros = [1,2,3,4,5,6]
print(cuadrados(numeros))