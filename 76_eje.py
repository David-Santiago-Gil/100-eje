# Función que cuenta las vocales en un texto
def contar_vocales(texto):
    return sum(1 for c in texto.lower() if c in "aeiou")

print("Vocales:", contar_vocales("Programación en Python"))