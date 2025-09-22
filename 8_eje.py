import random

# Función de juego de adivinar número
def adivinar():
    secreto = random.randint(1,10)  # Número aleatorio
    for intento in range(3):        # Máximo 3 intentos
        num = int(input("Adivina el número (1-10): "))
        if num == secreto:
            print("¡Correcto!")
            return
    print("Perdiste, era:", secreto)

# adivinar()  # Descomentar para jugar en consola