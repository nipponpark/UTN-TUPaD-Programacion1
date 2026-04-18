#Ejercicio 2 - Login Menu

usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0
acceso = False

while intentos < 3:
    print(f"Intento {intentos+1}/3")
    usuario = input("Usuario: ")
    clave = input("Clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido.")
        acceso = True
        break
    else:
        print("Error: credenciales inválidas.")
        intentos += 1

if not acceso:
    print("Cuenta bloqueada.")
else:
    salir = False

    while not salir:
        print("1) Estado  2) Cambiar clave  3) Mensaje  4) Salir")
        opcion = input("Opción: ")

        if not opcion.isdigit():
            print("Error: ingrese un número válido.")
            continue

        opcion = int(opcion)

        if opcion < 1 or opcion > 4:
            print("Error: opción fuera de rango.")
            continue

        if opcion == 1:
            print("Inscripto")

        elif opcion == 2:
            nueva = input("Nueva clave: ")

            if len(nueva) < 6:
                print("Error: mínimo 6 caracteres.")
                continue

            confirm = input("Confirmar clave: ")

            if nueva == confirm:
                clave_correcta = nueva
                print("Clave cambiada.")
            else:
                print("Error: no coinciden.")

        elif opcion == 3:
            print("¡Seguí adelante, vas bien!")

        elif opcion == 4:
            salir = True