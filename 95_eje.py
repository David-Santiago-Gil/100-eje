# Diccionario de alumnos con materias y notas
alumnos = {
    "Carlos":{"Mate":15,"Lengua":14},
    "Ana":{"Mate":20,"Lengua":19},
    "Luis":{"Mate":10,"Lengua":11}
}

# Función que calcula promedio de cada alumno
def promedios(dic):
    resultado = {}
    for alumno,materias in dic.items():
        promedio = sum(materias.values())/len(materias)
        resultado[alumno] = promedio
    return resultado

print(promedios(alumnos))