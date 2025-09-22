# Diccionario con productos y precios
productos = {"zapatillas": 200, "camiseta": 50, "gorra": 30}

# Función que aplica descuento
def aplicar_descuento(precio, descuento):
    return precio - (precio * descuento / 100)

# Lista de tuplas (producto, descuento%)
ofertas = [("zapatillas", 20), ("gorra", 10)]

for prod, desc in ofertas:
    nuevo_precio = aplicar_descuento(productos[prod], desc)
    print(f"{prod} con {desc}% de descuento = {nuevo_precio}")