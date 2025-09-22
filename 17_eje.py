# Diccionario con alumnos y si asistieron (True/False)
asistencia = {"Juan": True, "Ana": False, "Pedro": True}

# Función que cuenta ausentes y presentes
def resumen(dic):
    presentes = sum(1 for v in dic.values() if v)
    ausentes = len(dic) - presentes
    return (presentes, ausentes)

pres, aus = resumen(asistencia)
print("Presentes:", pres, "Ausentes:", aus)