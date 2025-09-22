# Función que convierte nota numérica a letra
def convertir(nota):
    if nota >= 90:
        return "A"
    elif nota >= 80:
        return "B"
    elif nota >= 70:
        return "C"
    elif nota >= 60:
        return "D"
    else:
        return "F"

# Lista de notas
notas = [95, 82, 76, 59]

resultado = [(n, convertir(n)) for n in notas]
print(resultado)