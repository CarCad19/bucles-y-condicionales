# Ejercicio 10: Primer múltiplo de 9

N = int(input("Ingresa N: "))
M = int(input("Ingresa M: "))

encontrado = False

for i in range(N, M + 1):
    if i % 9 == 0:
        print("Primer múltiplo de 9 es:", i)
        encontrado = True
        break

if not encontrado:
    print("No hay múltiplos de 9 en ese rango")