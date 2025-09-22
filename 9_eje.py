# Diccionario con el inventario
inventario = {"espada": 1, "escudo": 2, "poción": 5}

# Función que usa un ítem
def usar(item):
    if item in inventario and inventario[item] > 0:
        inventario[item] -= 1
        print("Usaste", item)
    else:
        print("No disponible")

usar("poción")
print(inventario)