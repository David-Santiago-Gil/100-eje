# Función que clasifica edad
def clasificar(edad):
    if edad < 13:
        return "Niño"
    elif edad < 19:
        return "Adolescente"
    elif edad < 80:
        return "Adulto"
    else:
        return "Anciano"

edades = [5, 15, 30, 70]

# Diccionario resultado
resultado = {e: clasificar(e) for e in edades}
print(resultado)