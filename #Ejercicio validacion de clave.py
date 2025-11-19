# Ejercicio 6: Validación de clave

clave_correcta = "python"
intentos = 0

while intentos < 3:
    clave = input("Ingresa la clave: ")

    if clave == clave_correcta:
        print("Acceso permitido")
        break
    else:
        print("Clave incorrecta")
        intentos += 1

if intentos == 3:
    print("Acceso denegado")