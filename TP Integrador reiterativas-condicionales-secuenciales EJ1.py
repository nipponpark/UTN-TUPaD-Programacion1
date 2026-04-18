#Ejercicio 1-Caja de Kiosco


nombre = input("Cliente: ")
while not nombre.isalpha():
    print("Error: solo letras.")
    nombre = input("Cliente: ")


cantidad = input("Cantidad de productos: ")
while not cantidad.isdigit() or int(cantidad) <= 0:
    print("Error: ingrese un número mayor a 0.")
    cantidad = input("Cantidad de productos: ")

cantidad = int(cantidad)

total_sin_desc = 0
total_con_desc = 0

for i in range(1, cantidad + 1):
    
    precio = input(f"Producto {i} - Precio: ")
    while not precio.isdigit():
        print("Error: precio inválido.")
        precio = input(f"Producto {i} - Precio: ")

    precio = int(precio)

    
    desc = input("Descuento (S/N): ").lower()
    while desc not in ["s", "n"]:
        print("Error: ingrese S o N.")
        desc = input("Descuento (S/N): ").lower()

    total_sin_desc += precio

    if desc == "s":
        precio_desc = precio * 0.9
        total_con_desc += precio_desc
    else:
        total_con_desc += precio

ahorro = total_sin_desc - total_con_desc
promedio = total_con_desc / cantidad

print(f"Total sin descuentos: ${total_sin_desc}")
print(f"Total con descuentos: ${total_con_desc:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")