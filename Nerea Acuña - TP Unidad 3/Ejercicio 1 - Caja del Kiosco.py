nombre = input("Nombre del cliente: ")

while not nombre.isalpha():
    print("Error: solo letras")
    nombre = input("Nombre del cliente: ")

cantidad = input("Cantidad de productos: ")

while not cantidad.isdigit() or int(cantidad) <= 0:
    print("Error: debe ser un número mayor a 0")
    cantidad = input("Cantidad de productos: ")

cantidad = int(cantidad)

total_sin_desc = 0
total_con_desc = 0

for i in range(cantidad):
    precio = input(f"Producto {i+1} - Precio: ")

    while not precio.isdigit():
        print("Error: debe ser un número")
        precio = input(f"Producto {i+1} - Precio: ")

    precio = int(precio)

    descuento = input("¿Tiene descuento? (S/N): ").lower()

    while descuento not in ["s", "n"]:
        print("Error: ingresar S o N")
        descuento = input("¿Tiene descuento? (S/N): ").lower()

    total_sin_desc += precio

    if descuento == "s":
        precio_desc = precio * 0.9
    else:
        precio_desc = precio

    total_con_desc += precio_desc

ahorro = total_sin_desc - total_con_desc
promedio = total_con_desc / cantidad

print(f"Total sin descuentos: ${total_sin_desc}")
print(f"Total con descuentos: ${total_con_desc:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")