# Diccionario con ventas de cada vendedor
ventas = {
    "David": [200, 300, 250],
    "Laura": [400, 500, 450],
    "Marta": [150, 200, 180]
}

# Función para calcular promedio
def promedio(lista):
    return sum(lista)/len(lista)

# Imprimir resultados
for vendedor, lista in ventas.items():
    print(vendedor, "promedio de ventas:", promedio(lista))