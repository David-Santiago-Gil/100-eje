import random

# Función que genera número y lo clasifica
def adivinar():
    numero = random.randint(1,20)
    if numero % 2 == 0:
        return (numero, "par")
    else:
        return (numero, "impar")

print("El número generado es:", adivinar())