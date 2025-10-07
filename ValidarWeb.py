# Validar un sitio Web

'''Supongamos que eres un administrador de sistemas y necesitas validar el acceso de los usuarios 
a un sitio web. Crea un script que verifique si el nombre de usuario y la contraseña ingresados son 
correctos y permita el acceso solo si ambos son correctos. 
Pista 1: Puedes crear dos listas, una con los nombre de usuario como por ejemplo…
 nombres_usuario = ["juan123", "ana456", „pedro789"] 
Y otra lista con las contraseñas guardadas para cada usuario… 
contraseñas = ["clave123", "clave456", „clave789"] 
Otra opción puede ser que crees una lista de listas con la forma: 
nombres_contraseñas = [ ["juan123“,"clave123"] , ["ana456“,“clave456“] , ["pedro789“,  
"clave789“] ] 
Despues puedes pedir el usuario y contraseña y comprobar si coinciden. 
Pista 2: Para verificar si el usuario y contraseña son correctos puedes crear un bucle donde 
recorras los nombres de usuario y compruebes con un if si el nombre de usuario introducido y la 
contraseña coinciden con los datos de tus listas.  '''

# Listas de nombres y contraseñas
nombres = ["Javi", "Lorena", "Nayara"]
contraseñas = ["123", "456", "789"]  # Contraseñas como strings

# Variable para controlar si el usuario ha ingresado credenciales correctas
autorizado = False

while not autorizado:
    # Solicitar credenciales al usuario
    nombre = input("Introduce un nombre de usuario: ")
    contraseña = input("Introduce contraseña: ")

    # Verificar si el usuario existe
    if nombre in nombres:
        # Obtener el índice del usuario
        indice = nombres.index(nombre)

        # Verificar si la contraseña es correcta
        if contraseña == contraseñas[indice]:
            print(f" Bienvenido a la página web, {nombre}")
            autorizado = True  # Salimos del bucle
        else:
            print("Contraseña incorrecta. Inténtalo de nuevo.")
    else:
        print("Nombre de usuario no encontrado. Inténtalo de nuevo.")
