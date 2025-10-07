# Listas numericas:

'''1. Crea una lista llamada “numeros“ que contenga los siguientes numeros enteros: 
[1,2,3,4,5,6,7,8,9,10]. '''
listaNumeros = [1, 2, 3 ,4 ,5 ,6 , 7, 8, 9, 10]

'''2. Crea una nueva lista con los números pares de la lista anterior en orden inverso '''
pares = []
for num in listaNumeros:
    if num % 2 == 0:
        pares.append(num)
pares.reverse()
print(pares)

'''3. Escribe un bucle que recorra la lista “numeros“ e imprima el cuadrado de cada numero por 
consola.  '''
cuadrado = []
for num in listaNumeros:
    cuadrado.append(num**2)
print(cuadrado)

'''4. Intenta rehacer los pasos 2 y 3  con el menor número de lineas posible (método de 
compresión).'''
#Paso 2
pares_invertidos = [num for num in listaNumeros if num % 2 == 0][::-1]
print(pares_invertidos)
#Paso3
cuadrado = [num**2 for num in listaNumeros]
print(cuadrado)

'''5. Usa un método que te devuelva el número más pequeño de la lista e imprímelo por pantalla '''
numPeque = float('inf')
for num in listaNumeros:
    if num < numPeque:
        numPeque = num
print(numPeque) 

'''6. Haz lo mismo con el número más alto'''
numAlto = 0
for num in listaNumeros:
    if num > numAlto:
        numAlto = num
print(numAlto) 

'''7. Suma todos los elementos de la lista con y sin un bucle. '''
suma = 0
for num in listaNumeros:
    suma += num
print(suma)
print(sum(listaNumeros))

'''8. Encuentra el índice correspondiente al número 8 en la lista original y en la lista resultante tras 
el punto 2'''
# Encuentra el índice del número 8 en la lista original
indice_original = listaNumeros.index(8)
print(f"Índice de 8 en la lista original: {indice_original}")

# Encuentra el índice del número 8 en la lista de pares invertidos
indice_pares_invertidos = pares_invertidos.index(8)
print(f"Índice de 8 en la lista de pares invertidos: {indice_pares_invertidos}")