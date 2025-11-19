# Ejercicio 8: Serie armónica

n = int(input("Ingresa un número: "))
suma = 0

for i in range(1, n + 1):
    suma += 1 / i

print("Suma armónica:", suma)