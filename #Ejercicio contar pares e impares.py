# Ejercicio 7: Contar pares e impares

pares = 0
impares = 0

while True:
    num = int(input("Ingresa un número (0 para terminar): "))

    if num == 0:
        break

    if num % 2 == 0:
        pares += 1
    else:
        impares += 1

print("Pares:", pares)
print("Impares:", impares)