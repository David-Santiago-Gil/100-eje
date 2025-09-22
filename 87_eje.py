# Diccionario con contactos
agenda = {
    "Carlos": "123456",
    "Ana": "654321"
}

# Función para buscar contacto
def buscar(nombre):
    return agenda.get(nombre, "No encontrado")

# Función para agregar nuevo contacto
def agregar(nombre, telefono):
    if nombre not in agenda:
        agenda[nombre] = telefono
        return "Contacto agregado"
    else:
        return "Contacto ya existe"

print(buscar("Carlos"))
print(agregar("Luis","777888"))
print("Agenda final:", agenda)