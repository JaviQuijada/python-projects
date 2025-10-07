# Mayusculas o minusculas 

''' Permite que el usuario introduzca una letra (del alfabeto latino) como input. Comprueba si esta es 
una mayúscula o una minúscula.'''
print("Introduce una letra del alfabeto latino")
letra = input()
if letra.isupper():# Introduzco el comando ".isupper()" para comprobar si la letra introducida es mayúscula.
    print("La letra introducida es mayúscula.")
else:# Si la letra no es mayúscula, entonces es minúscula.
    print("La letra introducida es minúscula.")
