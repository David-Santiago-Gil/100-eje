# Función que cuenta cuántas veces aparece cada carácter
def contar_caracteres(texto):
    dic = {}
    for c in texto:
        dic[c] = dic.get(c, 0) + 1
    return dic

cadena = "programación"
print(contar_caracteres(cadena))