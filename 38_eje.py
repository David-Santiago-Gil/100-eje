# Diccionario con personas y edades
personas = {"Juan": 20, "Ana": 25, "Luis": 30, "David": 40}

# Función que devuelve promedio
def promedio(dic):
    return sum(dic.values()) / len(dic)

print("Promedio de edades:", promedio(personas))