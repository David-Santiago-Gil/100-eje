# Función que cuenta palabras en un texto
def contar(texto):
    palabras = texto.split()
    dic = {}
    for p in palabras:
        dic[p] = dic.get(p, 0) + 1
    return dic

texto = "python es divertido y python es poderoso"
print(contar(texto))