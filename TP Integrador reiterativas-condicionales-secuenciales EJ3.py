#Ejercicio 3 Agenda

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

operador = input("Nombre del operador: ")
while not operador.isalpha():
    print("Error: solo letras.")
    operador = input("Nombre del operador: ")

salir = False

while not salir:
    print("\n1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")

    op = input("Opción: ")

    while not op.isdigit() or int(op) < 1 or int(op) > 5:
        print("Error: opción inválida.")
        op = input("Opción: ")

    op = int(op)

    if op == 1:
        dia = input("Día (1=Lunes, 2=Martes): ")
        while not dia.isdigit() or int(dia) not in [1, 2]:
            print("Error.")
            dia = input("Día (1=Lunes, 2=Martes): ")

        nombre = input("Paciente: ")
        while not nombre.isalpha():
            print("Error: solo letras.")
            nombre = input("Paciente: ")

        if int(dia) == 1:
            if (nombre == lunes1 or nombre == lunes2 or 
                nombre == lunes3 or nombre == lunes4):
                print("Error: ya existe ese paciente.")
            elif lunes1 == "":
                lunes1 = nombre
            elif lunes2 == "":
                lunes2 = nombre
            elif lunes3 == "":
                lunes3 = nombre
            elif lunes4 == "":
                lunes4 = nombre
            else:
                print("No hay cupos disponibles.")

        else:
            if (nombre == martes1 or nombre == martes2 or 
                nombre == martes3):
                print("Error: ya existe ese paciente.")
            elif martes1 == "":
                martes1 = nombre
            elif martes2 == "":
                martes2 = nombre
            elif martes3 == "":
                martes3 = nombre
            else:
                print("No hay cupos disponibles.")

    elif op == 2:
        dia = input("Día (1=Lunes, 2=Martes): ")
        while not dia.isdigit() or int(dia) not in [1, 2]:
            print("Error.")
            dia = input("Día (1=Lunes, 2=Martes): ")

        nombre = input("Paciente: ")
        while not nombre.isalpha():
            print("Error: solo letras.")
            nombre = input("Paciente: ")

        if int(dia) == 1:
            if lunes1 == nombre:
                lunes1 = ""
            elif lunes2 == nombre:
                lunes2 = ""
            elif lunes3 == nombre:
                lunes3 = ""
            elif lunes4 == nombre:
                lunes4 = ""
            else:
                print("Paciente no encontrado.")
        else:
            if martes1 == nombre:
                martes1 = ""
            elif martes2 == nombre:
                martes2 = ""
            elif martes3 == nombre:
                martes3 = ""
            else:
                print("Paciente no encontrado.")

    elif op == 3:
        dia = input("Día (1=Lunes, 2=Martes): ")
        while not dia.isdigit() or int(dia) not in [1, 2]:
            print("Error.")
            dia = input("Día (1=Lunes, 2=Martes): ")

        if int(dia) == 1:
            print("\nAgenda Lunes:")
            print("Turno 1:", lunes1 if lunes1 != "" else "(libre)")
            print("Turno 2:", lunes2 if lunes2 != "" else "(libre)")
            print("Turno 3:", lunes3 if lunes3 != "" else "(libre)")
            print("Turno 4:", lunes4 if lunes4 != "" else "(libre)")
        else:
            print("\nAgenda Martes:")
            print("Turno 1:", martes1 if martes1 != "" else "(libre)")
            print("Turno 2:", martes2 if martes2 != "" else "(libre)")
            print("Turno 3:", martes3 if martes3 != "" else "(libre)")

    elif op == 4:
        ocup_lunes = (lunes1 != "") + (lunes2 != "") + (lunes3 != "") + (lunes4 != "")
        ocup_martes = (martes1 != "") + (martes2 != "") + (martes3 != "")

        print("\nResumen:")
        print(f"Lunes: {ocup_lunes} ocupados / {4 - ocup_lunes} libres")
        print(f"Martes: {ocup_martes} ocupados / {3 - ocup_martes} libres")

        if ocup_lunes > ocup_martes:
            print("Día con más turnos: Lunes")
        elif ocup_martes > ocup_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Ambos días tienen la misma cantidad.")

    elif op == 5:
        print("Sistema cerrado.")
        salir = True