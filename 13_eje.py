# Función que valida una contraseña
def validar(password):
    reglas = {
        "longitud": len(password) >= 8,
        "mayúscula": any(c.isupper() for c in password),
        "número": any(c.isdigit() for c in password)
    }
    return reglas

# Lista de contraseñas a evaluar
passwords = ["abc123", "Seguro2025", "Clave"]

for p in passwords:
    print(p, validar(p))