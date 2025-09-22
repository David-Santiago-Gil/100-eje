# Función que convierte millas a km
def millas_a_km(millas):
    return millas * 1.60934

# Lista de distancias
distancias = [1, 5, 10, 42]

# Lista de tuplas (millas, km)
resultado = [(m, millas_a_km(m)) for m in distancias]
print(resultado)