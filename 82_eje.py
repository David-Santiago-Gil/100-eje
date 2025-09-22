# Diccionario con alumnos y lista de notas
alumnos = {
    "Carlos": [12, 15, 18],
    "Ana": [20, 19, 17],
    "Luis": [10, 11, 9]
}

# Función que devuelve promedios y estado
def evaluar(notas):
    promedio = sum(notas)/len(notas)
    return promedio, "Aprobado" if promedio >= 14 else "Reprobado"

# Procesar todos los alumnos
for alumno, notas in alumnos.items():
    prom, estado = evaluar(notas)
    print(f"{alumno} → Promedio: {prom:.2f}, Estado: {estado}")