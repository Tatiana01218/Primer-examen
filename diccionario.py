estudiantes = []

cantidad = int(input("¿Cuántos estudiantes desea ingresar? "))

for i in range(cantidad):
    print(f"\n--- Estudiante {i+1} ---")
    nombre = input("Ingrese el nombre: ")
    edad = int(input("Ingrese la edad: "))
    curso = input("Ingrese el curso: ")
    
    estudiante = {
        "Nombre": nombre,
        "Edad": edad,
        "Curso": curso
    }
    
    estudiantes.append(estudiante)

print("\nLista de estudiantes:")
for est in estudiantes:
    print(est)
