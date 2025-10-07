# Relacion entre números

''' Crea un script que pida al usuario 3 números diferentes y le indique si alguno de ellos es la suma 
de los otros dos. '''
print ("Introduce tres números diferentes")
num1 = float(input("Introduce el primer número: ")) 
num2 = float(input("Introduce el segundo número: "))
num3 = float(input("Introduce el tercer número: "))
if (num1 == num2 + num3) or (num2 == num1 + num3) or (num3 == num1 + num2):
    print ("Uno de los números es la suma de los otros dos")
else:
    print ("Ninguno de los números es la suma de los otros dos")
    