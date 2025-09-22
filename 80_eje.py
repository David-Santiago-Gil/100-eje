# Función que clasifica temperatura
def clima(temp):
    if temp < 0:
        return "Helado"
    elif temp < 20:
        return "Frío"
    elif temp < 30:
        return "Templado"
    else:
        return "Caluroso"

temps = [ -5, 10, 25, 35]
print({t: clima(t) for t in temps})