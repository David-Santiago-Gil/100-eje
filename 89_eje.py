# Carrito de compras como lista de tuplas (producto, precio)
carrito = [("pan",1.5),("leche",2.0),("queso",3.5)]

# Función que calcula el total
def total(carrito):
    return sum(precio for _,precio in carrito)

print("Carrito:", carrito)
print("Total a pagar:", total(carrito))