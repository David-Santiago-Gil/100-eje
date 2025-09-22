# Función que separa pares e impares
def separar(lista):
    return {"pares":[n for n in lista if n%2==0],
            "impares":[n for n in lista if n%2!=0]}

print(separar([1,2,3,4,5,6,7,8,9]))