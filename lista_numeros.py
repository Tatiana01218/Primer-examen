numeros = [12, 45, 67, 89, 23, 56, 78, 34, 90, 15]

print("Todos los números:")
for num in numeros:
    print(num)

print("\nNúmeros mayores que 50:")
for num in numeros:
    if num > 50:
        print(num)

numeros.append(12.5)
numeros.extend([45.8])


numeros.insert(3, 100.5)

numeros.remove(numeros[0])
numeros.pop()

print("\nLista final:", numeros)
print("Cantidad de elementos:", len(numeros))
