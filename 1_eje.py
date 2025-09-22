# Función que calcula el promedio de una lista de números
def promedio(lista):
    return sum(lista) / len(lista)

# Lista de notas de un estudiante
notas = [15, 18, 20, 14, 17]

# Llamamos a la función
resultado = promedio(notas)

# Condicional para determinar si aprueba
if resultado >= 15:
    print("Aprobado con promedio:", resultado)
else:
    print("Reprobado con promedio:", resultado)