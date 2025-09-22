# Funciones de conversión
def c_a_f(c): return (c*9/5)+32
def c_a_k(c): return c+273.15

# Lista de temperaturas en Celsius
celsius = [0, 25, 100]

# Lista de diccionarios con conversiones
conversiones = [{"C":c, "F":c_a_f(c), "K":c_a_k(c)} for c in celsius]
print(conversiones)