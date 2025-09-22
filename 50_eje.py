# Función que clasifica caracteres
def clasificar(texto):
    dic = {"vocales":[], "consonantes":[]}
    for c in texto.lower():
        if c.isalpha():
            if c in "aeiou":
                dic["vocales"].append(c)
            else:
                dic["consonantes"].append(c)
    return dic

print(clasificar("Python es Genial"))