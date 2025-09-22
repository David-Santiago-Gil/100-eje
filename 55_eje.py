import random

# Función que lanza un dado n veces
def lanzar(n):
    resultados = [random.randint(1,6) for _ in range(n)]
    return resultados

# Hacemos 5 lanzamientos
tiradas = lanzar(5)
print("Resultados:", tiradas)