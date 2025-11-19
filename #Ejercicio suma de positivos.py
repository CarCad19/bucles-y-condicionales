# Ejercicio 3: Suma de positivos

suma = 0

while True:
    num = int(input("Ingresa un número (0 para terminar): "))

    if num == 0:
        break

    if num < 0:
        continue

    suma += num

print("La suma total es:", suma)