# Función que calcula área según la figura
def area(figura, datos):
    if figura == "cuadrado":
        return datos[0] ** 2
    elif figura == "rectángulo":
        return datos[0] * datos[1]
    elif figura == "círculo":
        return 3.1416 * (datos[0] ** 2)
    else:
        return None

# Lista de tuplas (figura, datos)
figuras = [("cuadrado", (5,)), ("rectángulo", (4,6)), ("círculo", (3,))]

for f, d in figuras:
    print(f, "área:", area(f, d))