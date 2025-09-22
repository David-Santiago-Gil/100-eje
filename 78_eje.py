# Función que devuelve un diccionario {palabra: longitud}
def longitudes(palabras):
    return {p: len(p) for p in palabras}

lista = ["python","java","c","golang"]
print(longitudes(lista))