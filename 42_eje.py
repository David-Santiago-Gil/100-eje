# Función que clasifica temperatura
def clasificar(temp):
    if temp < 0:
        return "Congelado"
    elif temp < 20:
        return "Frío"
    elif temp < 30:
        return "Templado"
    else:
        return "Caliente"

# Lista de temperaturas
temps = [-5, 10, 25, 35]

# Diccionario resultado
resultado = {t: clasificar(t) for t in temps}
print(resultado)