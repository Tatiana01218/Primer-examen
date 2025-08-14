numeros = []

print("Ingrese 5 números decimales:")
for i in range(5):
    num = float(input(f"Número {i+1}: "))
    numeros.append(num)

promedio = sum(numeros) / len(numeros)

mayor = max(numeros)
menor = min(numeros)

numeros_ordenados = sorted(numeros)

print("\nLista original:", numeros)
print(f"Promedio: {promedio}")
print(f"Número mayor: {mayor}")
print(f"Número menor: {menor}")
print("Lista ordenada de menor a mayor:", numeros_ordenados)

