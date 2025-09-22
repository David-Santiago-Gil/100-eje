# Función que genera los primeros n números de Fibonacci
def fibonacci(n):
    seq = [0,1]
    for i in range(2,n):
        seq.append(seq[-1]+seq[-2])
    return seq[:n]

print("Fibonacci 10:", fibonacci(10))