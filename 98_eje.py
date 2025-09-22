# Diccionario de citas (paciente: fecha)
citas = {}

# Función para agendar
def agendar(paciente, fecha):
    if paciente not in citas:
        citas[paciente] = fecha
        return "Cita registrada"
    else:
        return "Ya tiene cita asignada"

print(agendar("Carlos","2025-09-20"))
print(agendar("Ana","2025-09-22"))
print(agendar("Carlos","2025-09-25"))
print("Citas:", citas)