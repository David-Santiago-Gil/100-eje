# Sistema básico de inventario con diccionario
# Cada producto tiene (cantidad, precio)

inventario = {
    "manzanas": [50, 0.5],
    "naranjas": [30, 0.8],
    "plátanos": [20, 0.3]
}

# Función para vender producto
def vender(producto, cantidad):
    if producto in inventario:
        if inventario[producto][0] >= cantidad:
            inventario[producto][0] -= cantidad
            total = cantidad * inventario[producto][1]
            return f"Venta realizada: {cantidad} {producto} por ${total:.2f}"
        else:
            return "No hay suficiente stock"
    else:
        return "Producto no encontrado"

# Ejecutamos operaciones
print(vender("manzanas", 10))
print(vender("naranjas", 40))
print("Inventario final:", inventario)