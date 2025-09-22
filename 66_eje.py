# Función que genera tabla de multiplicar
def tabla(num):
    return [num * i for i in range(1,11)]

numero = 7
print(f"Tabla del {numero}:", tabla(numero))