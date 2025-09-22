# Función que convierte horas en días y horas
def convertir(horas):
    dias = horas // 24
    resto = horas % 24
    return (dias, resto)

lista_horas = [25, 48, 73]

for h in lista_horas:
    d,r = convertir(h)
    print(f"{h} horas = {d} días y {r} horas")