#  Bucles Contraseña

'''Escribir un programa que almacene la cadena de caracteres 
contraseña en una variable, pregunte al usuario por la 
contraseña hasta que introduzca la contraseña correcta.
'''
#Asignar una variable con la contraseña
password = "nayara"
intento = ""

#Preguntar al usuario por la contraña correcta 
while intento != password:
    intento = input("Introduce la contraseña: ")
    #Repetir proceso hasta que la contraseña sea correcta
    if intento != password:
     print("Contraseña incorrecta vuelva a intentarlo")

print("Contraseña correcta. Acceso permitido")

    