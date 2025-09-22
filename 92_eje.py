# Lista de gastos como diccionario
gastos = {
    "comida": [50, 30, 40],
    "transporte": [10, 15, 20],
    "ocio": [25, 35]
}

# Función que suma cada categoría
def resumen(dic):
    return {cat: sum(valores) for cat,valores in dic.items()}

print("Resumen de gastos:", resumen(gastos))