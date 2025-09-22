# Función que cuenta las vocales en un texto
def contar_vocales(texto):
    dic = {v:0 for v in "aeiou"}  # Diccionario para cada vocal
    for letra in texto.lower():   # Recorremos cada letra
        if letra in dic:          # Si es vocal, la contamos
            dic[letra] += 1
    return dic

print(contar_vocales("Programación en Python"))