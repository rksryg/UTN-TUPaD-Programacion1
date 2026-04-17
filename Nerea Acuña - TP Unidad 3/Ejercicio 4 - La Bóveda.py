energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
racha_forzar = 0

nombre = input("Nombre del agente: ")

while not nombre.isalpha():
    print("Error: solo letras")
    nombre = input("Nombre del agente: ")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    
    if alarma and tiempo <= 3:
        print("Sistema bloqueado por alarma. PERDISTE.")
        break

    print("\n--- ESTADO ---")
    print(f"Energía: {energia} | Tiempo: {tiempo} | Cerraduras: {cerraduras_abiertas}")
    print("1) Forzar cerradura")
    print("2) Hackear panel")
    print("3) Descansar")

    opcion = input("Opción: ")

    while not opcion.isdigit() or int(opcion) not in [1,2,3]:
        print("Error: opción inválida")
        opcion = input("Opción: ")

    opcion = int(opcion)

    # 🔹 OPCIÓN 1: FORZAR
    if opcion == 1:
        energia -= 20
        tiempo -= 2
        racha_forzar += 1

        if racha_forzar == 3:
            print("Forzaste 3 veces seguidas. Se activó la alarma.")
            alarma = True
            continue

        if energia < 40:
            riesgo = input("Riesgo de alarma (1-3): ")

            while not riesgo.isdigit() or int(riesgo) not in [1,2,3]:
                print("Error")
                riesgo = input("Riesgo de alarma (1-3): ")

            if int(riesgo) == 3:
                alarma = True
                print("Se activó la alarma!")

        if not alarma:
            cerraduras_abiertas += 1
            print("Abriste una cerradura!")

    # 🔹 OPCIÓN 2: HACKEAR
    elif opcion == 2:
        energia -= 10
        tiempo -= 3
        racha_forzar = 0

        for i in range(4):
            print(f"Hackeando... paso {i+1}")
            codigo_parcial += "A"

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("Código completo! Se abrió una cerradura.")

    # 🔹 OPCIÓN 3: DESCANSAR
    elif opcion == 3:
        tiempo -= 1
        energia += 15
        racha_forzar = 0

        if energia > 100:
            energia = 100

        if alarma:
            energia -= 10

# 🔹 RESULTADO FINAL
if cerraduras_abiertas == 3:
    print("VICTORIA! Abriste la bóveda.")
elif energia <= 0 or tiempo <= 0:
    print("DERROTA. Te quedaste sin recursos.")