#Ejercicio 4 - Escape Room

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
racha_forzar = 0

nombre = input("Nombre del agente:")
while not nombre.isalpha():
    nombre = input("Nombre del agente:")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:

    print("\nEstado:", energia, "energía,", tiempo, "tiempo,", cerraduras_abiertas, "cerraduras")
    print("1. Forzar")
    print("2. Hackear")
    print("3. Descansar")

    opcion = input("Opción: ")

    while opcion not in ["1", "2", "3"]:
        opcion = input("Opción: ")

    
    if opcion == "1":
        energia -= 20
        tiempo -= 2
        racha_forzar += 1

        if racha_forzar == 3:
            alarma = True
            print("La cerradura se trabó.")
        else:
            if energia < 40:
                num = input("Elegí 1-3: ")
                if num == "3":
                    alarma = True

            if not alarma:
                cerraduras_abiertas += 1

    elif opcion == "2":
        energia -= 10
        tiempo -= 3
        racha_forzar = 0

        for i in range(4):
            print("Hackeando...")
            codigo_parcial += "A"

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1

    elif opcion == "3":
        energia += 15
        if energia > 100:
            energia = 100

        tiempo -= 1
        racha_forzar = 0

        if alarma:
            energia -= 10

    if alarma and tiempo <= 3:
        print("Sistema bloqueado.")
        break

if cerraduras_abiertas == 3:
    print("VICTORIA")
else:
    print("DERROTA")