# Función que convierte días
def convertir(dias):
    semanas = dias // 7
    resto = dias % 7
    return (semanas, resto)

dias_lista = [10, 25, 40]

for d in dias_lista:
    sem, rest = convertir(d)
    print(f"{d} días = {sem} semanas y {rest} días")