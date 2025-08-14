inventario = {}

for i in range(3):
    nombre = input(f"Ingrese el nombre del producto {i+1}: ")
    precio = float(input("Ingrese el precio del producto: "))
    cantidad = int(input("Ingrese la cantidad: "))
    inventario[nombre] = (precio, cantidad)

print("\n Inventario:")
for producto, (precio, cantidad) in inventario.items():
    print(f"{producto} → Precio: ${precio:.2f}, Cantidad: {cantidad}")

total = sum(precio * cantidad for precio, cantidad in inventario.values())
print(f"\n Valor total del inventario: ${total:.2f}")
