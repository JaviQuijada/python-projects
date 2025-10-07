# Numero Mayor de Cuatro, usando "while"
'''Pide al usuario que introduzca 4 números y devueve por pantalla 
los numeros introducidos en orden ascedente y el mayor de ellos'''

# Inicializar una lista de números
numeros = []
contador = 0

# Pedir a usuario que introduzca 4 numeros 
while contador < 4:
    numero = int(input("introduce un numero "))
    numeros.append(numero)
    contador += 1

"Test codigo"
#print(numeros)

# Devuelve por pantalla lista de números ordenados
print("Los números ordenados de forma ascendente son : ", sorted(numeros))

# Mostrar el número mayor de la lista de números
mayor = max(numeros)
print("El número mayor de la lista es : ",mayor)

