# Numero Mayor de Cuatro, usando "for"
'''Pide al usuario que introduzca 4 números y devueve por pantalla 
los numeros introducidos en orden ascedente y el mayor de ellos'''

# Inicializar una lista de numeros 
numeros = []

# Pedir al usuario que introduzca 4 números
for i in range(4):
    numero = int(input("Introduce un número: "))
    numeros.append(numero)

"Test de codigo"
#print(numeros)

# Ordenar los números de menor a mayor y muestralo por pantalla
numeros.sort()
print("Números ordenados de menor a mayor: ", numeros)

# Mostrar el número mayor de los introducidos
print("El número mayor es: ", numeros[-1])



