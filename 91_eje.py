# Diccionario con habitaciones y disponibilidad
hotel = {
    101: True,
    102: True,
    103: False
}

# Función para reservar
def reservar(habitacion):
    if habitacion in hotel:
        if hotel[habitacion]:
            hotel[habitacion] = False
            return f"Habitación {habitacion} reservada"
        else:
            return "Ya está ocupada"
    else:
        return "No existe esa habitación"

print(reservar(101))
print(reservar(103))
print("Estado final:", hotel)