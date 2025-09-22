# Lista de tareas como diccionario con estado
tareas = {
    "Estudiar Python": False,
    "Hacer ejercicio": True,
    "Leer un libro": False
}

# Función para completar tarea
def completar(tarea):
    if tarea in tareas:
        tareas[tarea] = True
        return "Tarea completada"
    return "Tarea no encontrada"

print(completar("Estudiar Python"))
print("Estado final:", tareas)