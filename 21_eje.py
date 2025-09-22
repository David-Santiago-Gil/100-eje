# Diccionario con alumnos y sus notas en varias materias
notas = {
    "Juan": {"matemáticas": [15, 18, 20], "historia": [12, 14, 16]},
    "Ana": {"matemáticas": [19, 17, 20], "historia": [18, 20, 19]}
}

# Función que calcula el promedio de una lista
def promedio(lista):
    return sum(lista)/len(lista)

# Recorremos cada alumno y materia
for alumno, materias in notas.items():
    for materia, lista in materias.items():
        prom = promedio(lista)
        print(alumno, "en", materia, ":", prom)