# Log-In

''' Crea un script que pida una contraseña al usuario (el script sabe cual es la contraseña correcta). 
Si la contraseña es correcta el script debe darle la bienvenida al usuario. De lo contrario debe 
indicarle que la contraseña es incorrecta y darle una segunda oportunidad de introducir la 
contraseña. Al segundo fallo debe mostrar un mensaje de error y terminar de ejecutarse.
 Cambia el script para que no distinga entre mayúsculas y minúsculas.'''
print("Log-In. Tienes dos intentos")
contraseña = "abracadabra"
intentos = 0
while intentos < 2:
    contraseña_usuario = input("Ingrese la contraseña: ")
    if contraseña_usuario.lower() == contraseña:
        print("Bienvenido")
        break
    else:
        print("Contraseña incorrecta, te quedan", intentos + 1, "Intentos")
        intentos += 1
else:
    print("Error, demasiados intentos")