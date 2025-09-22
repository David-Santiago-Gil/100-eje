# Diccionario con productos y precios
productos = {"pan":1.5,"leche":2.0,"queso":3.0}

# Función que calcula total de una compra
def calcular(lista):
    total = 0
    for item in lista:
        if item in productos:
            total += productos[item]
    return total

compra = ["pan","queso","leche","pan"]
print("Total de la compra:", calcular(compra))