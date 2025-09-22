# Lista de tuplas con números
pares = [(2,3), (5,7), (10,15)]

# Función que suma los elementos de una tupla
def sumar(tupla):
    return tupla[0] + tupla[1]

for t in pares:
    print(f"{t} = {sumar(t)}")