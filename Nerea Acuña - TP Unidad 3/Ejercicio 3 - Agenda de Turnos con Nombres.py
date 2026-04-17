# Inicialización de turnos (sin listas)
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

operador = input("Nombre del operador: ")

while not operador.isalpha():
    print("Error: solo letras")
    operador = input("Nombre del operador: ")

while True:
    print("\n1) Reservar turno")
    print("2) Cancelar turno")
    print("3) Ver agenda del día")
    print("4) Ver resumen general")
    print("5) Cerrar sistema")

    opcion = input("Opción: ")

    while not opcion.isdigit():
        print("Error: ingresar número")
        opcion = input("Opción: ")

    opcion = int(opcion)

    if opcion == 1:
        dia = input("Elegir día (1=Lunes, 2=Martes): ")

        while not dia.isdigit() or int(dia) not in [1, 2]:
            print("Error: día inválido")
            dia = input("Elegir día (1=Lunes, 2=Martes): ")

        dia = int(dia)

        nombre = input("Nombre del paciente: ")

        while not nombre.isalpha():
            print("Error: solo letras")
            nombre = input("Nombre del paciente: ")

        if dia == 1:
            if nombre in [lunes1, lunes2, lunes3, lunes4]:
                print("Ese nombre ya tiene turno en Lunes")
            elif lunes1 == "":
                lunes1 = nombre
            elif lunes2 == "":
                lunes2 = nombre
            elif lunes3 == "":
                lunes3 = nombre
            elif lunes4 == "":
                lunes4 = nombre
            else:
                print("No hay turnos disponibles en Lunes")

        else:
            if nombre in [martes1, martes2, martes3]:
                print("Ese nombre ya tiene turno en Martes")
            elif martes1 == "":
                martes1 = nombre
            elif martes2 == "":
                martes2 = nombre
            elif martes3 == "":
                martes3 = nombre
            else:
                print("No hay turnos disponibles en Martes")

    elif opcion == 2:
        dia = input("Elegir día (1=Lunes, 2=Martes): ")

        while not dia.isdigit() or int(dia) not in [1, 2]:
            print("Error: día inválido")
            dia = input("Elegir día (1=Lunes, 2=Martes): ")

        dia = int(dia)

        nombre = input("Nombre a cancelar: ")

        while not nombre.isalpha():
            print("Error: solo letras")
            nombre = input("Nombre a cancelar: ")

        if dia == 1:
            if lunes1 == nombre:
                lunes1 = ""
            elif lunes2 == nombre:
                lunes2 = ""
            elif lunes3 == nombre:
                lunes3 = ""
            elif lunes4 == nombre:
                lunes4 = ""
            else:
                print("No se encontró ese turno en Lunes")

        else:
            if martes1 == nombre:
                martes1 = ""
            elif martes2 == nombre:
                martes2 = ""
            elif martes3 == nombre:
                martes3 = ""
            else:
                print("No se encontró ese turno en Martes")

    elif opcion == 3:
        dia = input("Elegir día (1=Lunes, 2=Martes): ")

        while not dia.isdigit() or int(dia) not in [1, 2]:
            print("Error: día inválido")
            dia = input("Elegir día (1=Lunes, 2=Martes): ")

        dia = int(dia)

        if dia == 1:
            print("Lunes:")
            print("Turno 1:", lunes1 if lunes1 != "" else "(libre)")
            print("Turno 2:", lunes2 if lunes2 != "" else "(libre)")
            print("Turno 3:", lunes3 if lunes3 != "" else "(libre)")
            print("Turno 4:", lunes4 if lunes4 != "" else "(libre)")
        else:
            print("Martes:")
            print("Turno 1:", martes1 if martes1 != "" else "(libre)")
            print("Turno 2:", martes2 if martes2 != "" else "(libre)")
            print("Turno 3:", martes3 if martes3 != "" else "(libre)")

    elif opcion == 4:
        ocupados_lunes = 0
        ocupados_martes = 0

        if lunes1 != "": ocupados_lunes += 1
        if lunes2 != "": ocupados_lunes += 1
        if lunes3 != "": ocupados_lunes += 1
        if lunes4 != "": ocupados_lunes += 1

        if martes1 != "": ocupados_martes += 1
        if martes2 != "": ocupados_martes += 1
        if martes3 != "": ocupados_martes += 1

        print(f"Lunes: {ocupados_lunes} ocupados, {4 - ocupados_lunes} libres")
        print(f"Martes: {ocupados_martes} ocupados, {3 - ocupados_martes} libres")

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Ambos días tienen la misma cantidad de turnos")

    elif opcion == 5:
        print("Sistema cerrado")
        break