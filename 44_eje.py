# Lista de jugadores
jugadores = ["Ana","Luis","Pedro","Marta","David","Sofía"]

# Función que reparte en 2 equipos
def repartir(lista):
    equipo1, equipo2 = [], []
    for i, j in enumerate(lista):
        if i % 2 == 0:
            equipo1.append(j)
        else:
            equipo2.append(j)
    return {"Equipo1":equipo1, "Equipo2":equipo2}

print(repartir(jugadores))