# Diccionario con productos y sus precios
productos = {"manzana": 2, "pan": 1, "leche": 3}

# Lista que representará el carrito de compras
carrito = []

# Función para agregar productos al carrito
def agregar(producto):
    if producto in productos:  # Si el producto existe
        carrito.append((producto, productos[producto]))  # Se agrega como tupla
    else:
        print("Producto no disponible")

# Agregamos algunos productos
agregar("manzana")
agregar("leche")

# Calculamos el total
total = sum([precio for _, precio in carrito])
print("Carrito:", carrito)
print("Total a pagar:", total)