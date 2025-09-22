# Diccionario de estudiantes
notas = {"Carlos":15,"Ana":19,"Luis":13,"Marta":18}

# Ordenar por nota de mayor a menor
ranking = sorted(notas.items(), key=lambda x: x[1], reverse=True)

print("Ranking de estudiantes:")
for i,(nombre,nota) in enumerate(ranking, start=1):
    print(f"{i}. {nombre} - {nota}")