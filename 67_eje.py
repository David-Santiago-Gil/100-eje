# Función que busca palabra en lista
def buscar(palabra, lista):
    return palabra in lista

palabras = ["python","java","c++","html"]

print(buscar("python", palabras))  # True
print(buscar("ruby", palabras))    # False