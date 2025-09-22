# Diccionario de votos
candidatos = {"A": 0, "B": 0, "C": 0}

# Función que registra un voto
def votar(opcion):
    if opcion in candidatos:
        candidatos[opcion] += 1
        return "Voto registrado"
    else:
        return "Candidato inválido"

# Simulación de votos
for voto in ["A","B","A","C","B","A","X"]:
    print(votar(voto))

print("Resultados finales:", candidatos)