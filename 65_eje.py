# Función que evalúa seguridad de contraseña
def seguridad(clave):
    if len(clave) < 6:
        return "Débil"
    elif any(c.isdigit() for c in clave) and any(c.isupper() for c in clave):
        return "Fuerte"
    else:
        return "Media"

claves = ["abc", "seguro123", "ClaveFuerte1"]

# Diccionario con resultados
print({c: seguridad(c) for c in claves})