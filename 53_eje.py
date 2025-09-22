# Función que evalúa una nota
def evaluar(nota):
    return "Aprobado" if nota >= 11 else "Reprobado"

notas = [8, 12, 15, 10]

# Diccionario resultado
resultado = {n: evaluar(n) for n in notas}
print(resultado)