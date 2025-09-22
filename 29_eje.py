# Función que calcula potencia con ciclo
def potencia(base, exponente):
    resultado = 1
    for _ in range(exponente):
        resultado *= base
    return resultado

# Lista de tuplas (base, exponente)
datos = [(2,3), (5,2), (3,4)]

for b,e in datos:
    print(f"{b}^{e} = {potencia(b,e)}")