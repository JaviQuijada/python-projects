#VALIDACIÓN DE FORMULARIO 
'''
Crea un programa que valide un formulario de registro. Crea una función 
llamada validar_formulario que reciba diferentes campos de un formulario 
(nombre, correo electrónico y número de teléfono) y verifique si los valores 
ingresados cumplen con los requisitos especificados, siendo estos:
 1. Que el nombre tenga una longitud minima de 3 caracteres
 2. Que el teléfono este conformado por dígitos y tenga una longitud de 9 
caracteres
 3. Que el email contenga un “@“ y un “.”
 '''

# Funcion para validar formulario
def validar_formulario(nombre, correo, telefono):
    errores = []

# Validar nombre
    if len(nombre.strip()) >= 3:
            print("El nombre es correcto")
    else:
        errores.append("No has introducido un nombre correcto (minimo 3 caracteres)")
# Validar coreo        
    if "@" in correo and "." in correo:
        print("El correo es correcto")
    else:
        errores.append("El correo debe de tener '@' y '.'")
# Validar telefono
    if len(telefono) == 9:
        print("El telefono es correcto")
    else:
        errores.append("El telefono debe tener 9 digitos") 
# Resultado final
    if not errores:
         print("\n La informacion es correcta, formulario aceptado")
    else:
         print("\n Se encontraron los siguientes errores: ") 
         for error in errores :
              print(error)    
validar_formulario("Javi", "javier.quijada@gmail.com", "655973751")        
