# Diccionario con libros y disponibilidad
biblioteca = {
    "Harry Potter": True,
    "1984": True,
    "El Principito": False
}

# Función para pedir un libro
def pedir(libro):
    if libro in biblioteca:
        if biblioteca[libro]:
            biblioteca[libro] = False
            return f"Has tomado prestado {libro}"
        else:
            return "Libro no disponible"
    else:
        return "Libro no encontrado"

print(pedir("Harry Potter"))
print(pedir("El Principito"))
print("Estado final:", biblioteca)