numeros = []

while True:
    print("\n MENÚ DE OPCIONES")
    print("1. Añadir un número")
    print("2. Insertar un número en una posición específica")
    print("3. Eliminar por valor")
    print("4. Eliminar por índice")
    print("5. Mostrar lista")
    print("6. Salir")

    opcion = input("Seleccione una opción (1-6): ")

    if opcion == "1":
        num = float(input("Ingrese el número: "))
        numeros.append(num)
        print(" Número añadido.")

    elif opcion == "2":
        num = float(input("Ingrese el número: "))
        pos = int(input("Ingrese la posición (0, 1, 2...): "))
        if 0 <= pos <= len(numeros):
            numeros.insert(pos, num)
            print(" Número insertado.")
        else:
            print(" Posición no válida.")

    elif opcion == "3":
        num = float(input("Ingrese el número a eliminar: "))
        if num in numeros:
            numeros.remove(num)
            print("Número eliminado.")
        else:
            print(" El número no está en la lista.")

    elif opcion == "4":
        pos = int(input("Ingrese el índice a eliminar: "))
        if 0 <= pos < len(numeros):
            eliminado = numeros.pop(pos)
            print(f" Número {eliminado} eliminado.")
        else:
            print(" Índice no válido.")

    elif opcion == "5":
        print("\n Lista actual:", numeros)

    elif opcion == "6":
        print("Saliendo del programa...")
        break

    else:
        print(" Opción no válida, intente de nuevo.")
    



