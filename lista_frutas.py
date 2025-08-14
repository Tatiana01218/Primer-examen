frutas = []
for i in range(5):
    fruta = input(f"Ingrese la fruta {i+1}: ")
    frutas.append(fruta)

frutas_ordenadas = sorted(frutas)

print("\nLista de frutas en orden alfabético:")
print(frutas_ordenadas)

with open("frutas.txt", "w") as archivo:
    for fruta in frutas_ordenadas:
        archivo.write(fruta + "\n")

print("\nLista guardada en 'frutas.txt'")
