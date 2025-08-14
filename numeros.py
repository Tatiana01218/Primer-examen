entrada = input("Ingrese 4 números separados por comas: ")

numeros = tuple(map(float, entrada.split(",")))

promedio = sum(numeros) / len(numeros)
maximo = max(numeros)
minimo = min(numeros)

print("\nTupla de números:", numeros)
print(f"Promedio: {promedio}")
print(f"Valor máximo: {maximo}")
print(f"Valor mínimo: {minimo}")
