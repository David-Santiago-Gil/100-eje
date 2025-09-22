# Diccionario con candidatos y votos
votos = {"A": 0, "B": 0, "C": 0}

# Función para registrar un voto
def votar(candidato):
    if candidato in votos:
        votos[candidato] += 1
    else:
        print("Candidato no válido")

# Simulamos votos
for v in ["A","B","A","C","A","B"]:
    votar(v)

print("Resultados:", votos)