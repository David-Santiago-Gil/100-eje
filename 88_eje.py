# Función que convierte nota numérica a letra
def calificar(nota):
    if nota >= 18: return "A"
    elif nota >= 15: return "B"
    elif nota >= 12: return "C"
    else: return "D"

# Lista de estudiantes
estudiantes = {"Carlos":16,"Ana":19,"Luis":11}

# Diccionario con resultados
resultado = {e: calificar(n) for e,n in estudiantes.items()}
print(resultado)