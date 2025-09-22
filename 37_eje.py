import random

# Opciones disponibles
opciones = ["piedra", "papel", "tijera"]

# Función que determina ganador
def jugar(eleccion):
    pc = random.choice(opciones)
    if eleccion == pc:
        return ("Empate", pc)
    elif (eleccion, pc) in [("piedra","tijera"), ("papel","piedra"), ("tijera","papel")]:
        return ("Ganaste", pc)
    else:
        return ("Perdiste", pc)

print(jugar("piedra"))