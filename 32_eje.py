# Función que verifica si una palabra es palíndromo
def es_palindromo(palabra):
    return palabra == palabra[::-1]

# Lista de palabras
palabras = ["oso", "python", "radar", "casa"]

# Diccionario con resultados
resultado = {p: es_palindromo(p) for p in palabras}
print(resultado)