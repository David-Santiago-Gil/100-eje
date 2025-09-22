# Función que clasifica una edad en un rango
def clasificar(edad):
    if edad < 12:
        return "Niño"
    elif edad < 18:
        return "Adolescente"
    elif edad < 60:
        return "Adulto"
    else:
        return "Adulto mayor"

# Lista de edades
edades = [5, 18, 25, 65]

# Diccionario resultado
clasificacion = {e: clasificar(e) for e in edades}
print(clasificacion)