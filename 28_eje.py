# Función que convierte un número binario (en string) a decimal
def binario_a_decimal(binario):
    return int(binario, 2)

# Lista de binarios
binarios = ["1010", "111", "1001"]

# Resultado como diccionario
resultado = {b: binario_a_decimal(b) for b in binarios}
print(resultado)