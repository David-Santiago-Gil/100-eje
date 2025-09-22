# Función que calcula propina según porcentaje
def propina(total, porcentaje):
    return total * (porcentaje/100)

# Lista de cuentas (total, %propina)
cuentas = [(100,10), (250,15), (80,20)]

for total, porc in cuentas:
    print(f"Cuenta: {total}, Propina: {propina(total,porc)}")