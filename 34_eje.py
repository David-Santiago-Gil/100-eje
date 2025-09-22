# Diccionario con saldo por usuario
cuentas = {"David": 500, "Ana": 300}

# Función para retirar dinero
def retirar(nombre, monto):
    if nombre in cuentas and cuentas[nombre] >= monto:
        cuentas[nombre] -= monto
        print(f"Retiro exitoso. Nuevo saldo: {cuentas[nombre]}")
    else:
        print("Fondos insuficientes o cuenta no encontrada")

retirar("David", 200)
retirar("Ana", 400)