# Función que cuenta letras mayúsculas y minúsculas
def contar(texto):
    mayus = sum(1 for c in texto if c.isupper())
    minus = sum(1 for c in texto if c.islower())
    return {"mayúsculas": mayus, "minúsculas": minus}

print(contar("Python Es Genial"))