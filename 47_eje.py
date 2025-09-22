# Diccionario con alumnos y notas
alumnos = {"David":[12,15,14], "Ana":[18,19,20], "Luis":[10,11,12]}

# Función que determina aprobado/reprobado
def estado(notas):
    prom = sum(notas)/len(notas)
    return "Aprobado" if prom >= 14 else "Reprobado"

for alumno, notas in alumnos.items():
    print(alumno, ":", estado(notas))