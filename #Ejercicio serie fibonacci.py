# Ejercicio 1: Serie Fibonacci hasta N

N = int(input("Ingresa un número: "))

a = 0
b = 1

print("Serie Fibonacci:")

while a <= N:
    print(a)
    c = a + b
    a = b
    b = c