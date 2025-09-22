# Función que convierte grados Celsius a Fahrenheit
def celsius_a_fahrenheit(c):
    return (c * 9/5) + 32

# Lista de temperaturas
datos = [0, 20, 37, 100]

# Lista de tuplas con la conversión
conversion = [(c, celsius_a_fahrenheit(c)) for c in datos]
print(conversion)