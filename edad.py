def clasificar_edad(edad: int) -> str:
    if edad < 0:
        return "Error: la edad no puede ser negativa"
    
    if edad < 12:
        return "Niño"
    elif 12 <= edad <= 17:
        return "Adolescente"
    elif 18 <= edad <= 64:
        return "Adulto"
    else:
        return "Adulto mayor"

try:
    edad_usuario = int(input("Ingrese su edad: "))
    resultado = clasificar_edad(edad_usuario)
    print(f"Clasificación: {resultado}")
except ValueError:
    print("Error: Debe ingresar un número entero.")
