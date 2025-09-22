# Función que convierte °C a °F
def c_a_f(c):
    return (c * 9/5) + 32

# Lista de temperaturas
temps = [0, 25, 37, 100]

for t in temps:
    print(f"{t}°C = {c_a_f(t)}°F")