# Diccionario con tasas de cambio en relación al dólar
tasas = {"euro": 0.93, "yen": 147.5, "peso": 4100}

# Función para convertir dólares a otra moneda
def convertir(dolares, moneda):
    if moneda in tasas:
        return dolares * tasas[moneda]
    else:
        return None

# Lista de conversiones a probar
montos = [10, 50, 100]

for m in montos:
    resultado = convertir(m, "peso")
    print(f"{m} USD = {resultado} pesos")