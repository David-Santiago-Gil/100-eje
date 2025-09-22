# Función que genera serie Fibonacci hasta n términos
def fibonacci(n):
    serie = [0,1]
    for _ in range(2,n):
        serie.append(serie[-1]+serie[-2])
    return serie

# Lista con 10 números de Fibonacci
print(fibonacci(10))