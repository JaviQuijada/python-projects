# Operaciones aritmeticas

''' a. Crea un script que muestre por pantalla el resultado de la siguiente operación aritmética:
 
 (3+2)2
 (---)
 (2*5)'''

operacion = ((3+2)/(2*5))**2
print(operacion)

'''b. Escribe un programa que lea un entero positivo, n, introducido por el usuario y después 
muestre por pantalla el resultado de la siguiente operación:

 n(n +1)
 ------
    2'''
print("Introduce un número entero positivo")
n = int(input())
operacion = (n*(n+1))/2
print(operacion)

''' c. Escribe un programa que pida al usuario dos números enteros y muestre por pantalla los 
números de entrada, el cociente y el resto. '''
print("Introduce un número entero")
n1 = int(input())
print("Introduce otro número entero")
n2 = int(input())
cociente = n1 //n2
resto = n1 % n2
print("El cociente de la división es: ", cociente, "El resto de la división es: ", resto)

