# Lista de tareas (cada tarea es un diccionario)
tareas = [
    {"tarea": "Estudiar", "hecho": False},
    {"tarea": "Hacer ejercicio", "hecho": True},
    {"tarea": "Leer", "hecho": False}
]

# Función que muestra tareas pendientes
def pendientes(lista):
    return [t["tarea"] for t in lista if not t["hecho"]]

print("Tareas pendientes:", pendientes(tareas))