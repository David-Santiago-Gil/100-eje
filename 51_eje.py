# Diccionario con empleados y sus salarios
empleados = {"Santiago": 1200, "Luis": 1500, "Marta": 1000}

# Función que aplica un bono del 10% si el salario < 1300
def calcular_bono(salario):
    if salario < 1300:
        return salario * 1.10
    return salario

# Crear diccionario con resultados
resultado = {e: calcular_bono(s) for e, s in empleados.items()}
print(resultado)