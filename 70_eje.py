# Diccionario con productos y precios
productos = {"pan":1.5, "leche":2.0, "queso":3.5}

# Función que suma los valores del diccionario
def total(dic):
    return sum(dic.values())

print("Total de la compra =", total(productos))