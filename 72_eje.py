# Función que clasifica palabras según longitud
def clasificar(palabras):
    return {"cortas":[p for p in palabras if len(p)<=4],
            "largas":[p for p in palabras if len(p)>4]}

lista = ["sol", "python", "casa", "estrella"]
print(clasificar(lista))