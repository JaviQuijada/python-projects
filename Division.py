# División
''' Escribir un programa que pida al usuario dos números y muestre por pantalla su división. Si el 
divisor es cero el programa debe mostrar un error.'''
print("Division")
num1 = int(input("Ingrese un número:"))
num2 = int(input("Ingrese otro número:"))
if num2 == 0:
    print("Error, no se puede dividr entre 0")
else:
    print("La división de", num1, "entre", num2, "es", num1/num2)

