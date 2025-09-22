# Función que calcula edad con base en el año actual
def calcular_edad(año_nacimiento, año_actual=2025):
    return año_actual - año_nacimiento

años = [2000, 1995, 2010]

# Lista de tuplas (año_nacimiento, edad)
edades = [(a, calcular_edad(a)) for a in años]
print(edades)