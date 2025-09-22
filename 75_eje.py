# Función que aplica un descuento dado en porcentaje
def descuento(precio, porc):
    return precio - (precio*porc/100)

productos = {"zapatos":100, "camisa":50, "pantalón":80}

# Aplica 20% de descuento a todos
print({p: descuento(precio,20) for p,precio in productos.items()})