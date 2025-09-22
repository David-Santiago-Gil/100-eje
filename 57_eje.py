# Función que calcula perímetro según la figura
def perimetro(figura, datos):
    if figura == "cuadrado":
        return 4 * datos[0]
    elif figura == "rectángulo":
        return 2 * (datos[0] + datos[1])
    elif figura == "círculo":
        return 2 * 3.1416 * datos[0]
    else:
        return None

# Lista de tuplas (figura, datos)
figuras = [("cuadrado", (5,)), ("rectángulo", (4,6)), ("círculo", (3,))]

for f, d in figuras:
    print(f, "perímetro:", perimetro(f, d))