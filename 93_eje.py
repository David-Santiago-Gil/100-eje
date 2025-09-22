# Diccionario de alumnos con asistencias
asistencia = {"Carlos":0,"Ana":0,"Luis":0}

# Función que marca asistencia
def marcar(nombre):
    if nombre in asistencia:
        asistencia[nombre] += 1
        return f"Asistencia marcada para {nombre}"
    return "Alumno no registrado"

for alumno in ["Carlos","Ana","Luis","Carlos","Ana"]:
    print(marcar(alumno))

print("Registro final:", asistencia)