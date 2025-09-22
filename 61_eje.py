# Función que convierte millas a km (1 milla = 1.609 km)
def millas_a_km(millas):
    return millas * 1.609

lista = [1, 5, 10]

# Ciclo para mostrar conversiones
for m in lista:
    print(f"{m} millas = {millas_a_km(m)} km")