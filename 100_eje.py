# Diccionario de alumnos y notas
notas = {
    "Carlos":[12,14,15,16],
    "Ana":[18,20,19,17],
    "Luis":[10,11,9,12]
}

# Función que devuelve promedio, máximo y mínimo
def estadisticas(notas):
    resultado = {}
    for alumno,valores in notas.items():
        promedio = sum(valores)/len(valores)
        mayor = max(valores)
        menor = min(valores)
        resultado[alumno] = (promedio, mayor, menor)
    return resultado

print("Estadísticas:", estadisticas(notas))