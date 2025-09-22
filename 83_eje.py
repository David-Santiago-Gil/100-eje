# Diccionario con usuarios y su saldo
cuentas = {"Ana": 500, "Luis": 300, "Marta": 1000}

# Función de retiro
def retirar(usuario, monto):
    if usuario in cuentas:
        if monto <= cuentas[usuario]:
            cuentas[usuario] -= monto
            return f"Retiro exitoso. Nuevo saldo: {cuentas[usuario]}"
        else:
            return "Fondos insuficientes"
    else:
        return "Cuenta no encontrada"

# Operaciones
print(retirar("Ana", 200))
print(retirar("Luis", 400))
print("Cuentas:", cuentas)