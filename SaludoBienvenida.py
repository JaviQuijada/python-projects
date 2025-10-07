#Ejercio de Bienvenida
''' 1. Escribe un programa que almacene el string ‘estas usando python’ en una variable y luego 
muestre por pantalla el contenido de la variable.'''
titulo1 = "Estas usando Python"
print(titulo1)

''' 2. Amplía el programa para que pregunte el nombre de usuario en la terminal y después muestre 
por pantalla el mensaje: ‘¡Hola, <nombre>, estas usando python! (<nombre> es el nombre que 
el usuario hay introducido)'''
print("¿Cual es tu nombre?")
nombre = input()

'''3. Usa una función interna de python que actúe sobre el string que has creado antes para que el 
mensaje que imprima sea: ‘¡HOLA, <NOMBRE>, ESTAS USANDO PYTHON!'''
print("¡Hola, " + nombre.upper() + ", " + titulo1.upper() + "!")

''' 4. Cambia el script para que el mensaje se imprima al completo en minúsculas (usa de nuevo 
una función interna de python)'''
print("¡Hola, " + nombre.lower() + ", " + titulo1.lower() + "!")

''' 5. Cambia el script para que, sin importar como introduzca el usuario el nombre, lo formatee para 
que tenga el formato correcto, es decir con la primera letra en mayúsculas y las demás en 
minúscula (Si el usuario introduce el nombre ferNanDO, el programa deberá formatear el 
nombre a Fernando)'''
print("¡Hola, " + nombre.title() + ", " + titulo1.lower() + "!")

''' 6. Amplía el script para que si por error el usuario introduce un nombre con un punto en medio, el 
programa automáticamente lo borre (Si el usuario introduce el nombre Fern.ando, el programa 
deberá formatear el nombre a Fernando)'''
print("¡Hola, " + nombre.replace(".","").title() + ", " + titulo1.lower() + "!")

''' 7. Consigue que el mensaje final sea: ‘¡Hola, <Nombre>, estas usando Python!’'''
print("¡Hola, " + nombre.replace(".","").title() + ", " + titulo1 + "!")