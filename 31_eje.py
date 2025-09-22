# Diccionario con productos y precios
productos = {"laptop": 1500, "mouse": 50, "teclado": 100}

# Función que aplica IVA (18%)
def aplicar_iva(precio):
    return precio * 1.18

# Creamos lista de tuplas (producto, precio con IVA)
resultado = [(p, aplicar_iva(pre)) for p, pre in productos.items()]
print(resultado)