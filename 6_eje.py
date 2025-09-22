# Diccionario con alumnos y sus calificaciones
calificaciones = {"Santiago": [12, 14, 15], "David": [18, 19, 20]}

# Función para calcular el promedio de un alumno
def promedio(alumno):
    notas = calificaciones[alumno]
    return sum(notas)/len(notas)

# Ciclo que revisa cada alumno
for alumno in calificaciones:
    prom = promedio(alumno)
    if prom >= 14:
        print(alumno, "aprobado con", prom)
    else:
        print(alumno, "reprobado con", prom)