# Diccionario con ciudad y temperaturas
ciudades = {
    "Lima":[25,26,24,23],
    "Bogotá":[18,17,19,20],
    "México":[30,29,31,32]
}

# Función que calcula promedio por ciudad
def promedios(dic):
    return {c: sum(t)/len(t) for c,t in dic.items()}

print("Promedio de temperaturas:", promedios(ciudades))