# Lista de tuplas (producto, precio)
productos = [("Laptop", 1200), ("Teléfono", 800), ("Audífonos", 100)]

# Función para calcular precio con impuesto
def aplicar_impuesto(lista, tasa):
    resultado = {}
    for prod, precio in lista:
        total = precio + (precio*tasa/100)
        resultado[prod] = total
    return resultado

print(aplicar_impuesto(productos, 18))