numeros = (5, 10, 15, 20, 25, 30)
print("Tupla original:", numeros)

lista_numeros = list(numeros)

lista_numeros.append(12.5)

numeros = tuple(lista_numeros)

print("Tupla final:", numeros)

print("Valor en la posición 4:", numeros[3])

print("Total de elementos:", len(numeros))
