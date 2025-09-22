# Función que genera la tabla de multiplicar de un número
def tabla(num):
    return [(num, i, num*i) for i in range(1,11)]

numero = 7
resultado = tabla(numero)

# Imprimir la tabla con formato
for a,b,c in resultado:
    print(f"{a} x {b} = {c}")