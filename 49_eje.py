# Función que calcula interés simple
def interes(capital, tasa, tiempo):
    return capital * tasa * tiempo / 100

# Lista de tuplas (capital, tasa%, tiempo en años)
casos = [(1000,5,2), (2000,3,4), (1500,7,1)]

for c,t,i in casos:
    print(f"Interés sobre {c} a {t}% en {i} años = {interes(c,t,i)}")