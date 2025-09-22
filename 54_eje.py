# Función que convierte gramos a kilogramos
def convertir(gramos):
    return gramos / 1000

pesos = [500, 1500, 10000]

# Lista de tuplas (gramos, kg)
conversion = [(g, convertir(g)) for g in pesos]
print(conversion)