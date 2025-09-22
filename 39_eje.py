# Productos disponibles
productos = {"arroz": 3, "pollo": 10, "huevos": 5}
carrito = []

# Función para agregar al carrito
def agregar(producto, cantidad):
    if producto in productos:
        carrito.append((producto, productos[producto]*cantidad))
    else:
        print("Producto no encontrado")

agregar("arroz", 2)
agregar("pollo", 1)

total = sum([p[1] for p in carrito])
print("Carrito:", carrito)
print("Total:", total)