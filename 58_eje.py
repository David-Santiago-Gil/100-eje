# Función que clasifica los números
def clasificar(lista):
    dic = {"positivos":0, "negativos":0, "ceros":0}
    for n in lista:
        if n > 0:
            dic["positivos"] += 1
        elif n < 0:
            dic["negativos"] += 1
        else:
            dic["ceros"] += 1
    return dic

print(clasificar([10, -5, 0, 3, -2, 0, 8]))