# Función que convierte segundos
def convertir(segundos):
    horas = segundos // 3600
    minutos = (segundos % 3600) // 60
    seg = segundos % 60
    return (horas, minutos, seg)

tiempos = [3661, 7322, 59]

for t in tiempos:
    h,m,s = convertir(t)
    print(f"{t} segundos = {h}h {m}m {s}s")