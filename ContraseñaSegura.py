# Contrasña segura

'''Por motivos de seguridad una contraseña debe tener una vocal en minúscula, dos símbolos 
especiales diferentes (pueden ser solo * o #). Dada una contraseña ingresada por el usuario, 
comprueba si es una contraseña segura e indícalo por pantalla.'''
print("Contraseña segura")
print ("Por motivos de seguridad una contraseña debe tener una vocal en minúscula, dos símbolos especiales diferentes (pueden ser solo * o #).")
contraseña = input("Ingrese una contraseña: ")
vocales = "aeiou"
simbolos = "*#" 
vocal = False
simbolo = False 
simbolos_diferentes = False
simbolo1 = "*"
simbolo2 = "#"
for i in contraseña:
    if i in vocales:
        vocal = True
    if i in simbolos:
        simbolo = True
    if i == "*":
        simbolo1 = True
    if i == "#":
        simbolo2 = True
if vocal and simbolo and simbolo1 and simbolo2:
    print("Contraseña segura")
else:
    print("Contraseña no segura")