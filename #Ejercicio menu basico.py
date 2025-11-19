# Ejercicio 4: Menú básico

opcion = 0

while opcion != 3:
    print("\n1. Sumar")
    print("2. Restar")
    print("3. Salir")

    opcion = int(input("Elige una opción: "))

    if opcion == 1:
        a = int(input("Número 1: "))
        b = int(input("Número 2: "))
        print("Resultado:", a + b)

    elif opcion == 2:
        a = int(input("Número 1: "))
        b = int(input("Número 2: "))
        print("Resultado:", a - b)

    elif opcion == 3:
        print("Saliendo...")
    else:
        print("Opción inválida")