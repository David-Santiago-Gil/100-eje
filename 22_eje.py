# Función que convierte horas a minutos y segundos
def convertir(horas):
    minutos = horas * 60
    segundos = horas * 3600
    return (minutos, segundos)

horas_lista = [1, 2.5, 5]

for h in horas_lista:
    m, s = convertir(h)
    print(f"{h} horas = {m} minutos = {s} segundos")