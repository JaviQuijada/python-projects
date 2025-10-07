# Bucles 1 
'''1. Escribe un programa que pida al usuario un número entero y muestre por pantalla una 
estructura como la de más abajo, donde el valor de entrada es el número de estrellas en el 
centro de la estructura. 
* 
** 
*** 
**** 
***** 
**** 
*** 
** 
* '''

#Pedir a usuario que introduzca un número entero.
num = int(input ("Introduce un numero entero "))

#Convertir la estructura como indica el ejemplo
for i in range(0, num ):
    print("*" * i + " " * (num - i))

#Invertimos el orden para hacer el dibujo al reves 
for i in range(num, 0, -1):
    print("*" * i + " " * (num - i))
