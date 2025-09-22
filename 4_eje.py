# Diccionario con contactos (clave: nombre, valor: tupla con teléfono y correo)
agenda = {"David": ("3133568187", "gilsantiagodepa@mail.com"), "Ana": ("3146784578", "ramosdepaana@mail.com")}

# Función para buscar un contacto
def buscar(nombre):
    if nombre in agenda:
        print("Teléfono:", agenda[nombre][0], "Correo:", agenda[nombre][1])
    else:
        print("Contacto no encontrado")

buscar("David")
buscar("Luis")