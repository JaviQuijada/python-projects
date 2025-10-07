# SCRABEL

'''Supongamos una lista de de caracteres llamada “palabras“ que representa una mano de 
Scrabble. Cada string contiene dos caracteres: el primer carácter es la letra de una ficha y el 
segundo el numero que representa los puntos de la ficha. Por ejemplo, el string "A5" representa la 
ficha con la letra A y un valor de 5 puntos. Crea un script que calcule el valor total de los puntos 
en una mano de scrabble. El valor total será la suma de los puntos de todas las fichas de la mano.  '''

# creamos la lista
palabras = ["A5","B2","C3","F1","A2","L1","R3"]
numeros = []
# Separar los numeros de la lista.
for palabra in palabras:
    numero = int(palabra[1:])
    numeros.append(numero)
print("Los puntos de cada letra son: ", numeros)

# Calculamos la puntacion según los numeros incluiods en el string de la lista 
total_puntos = 0
total_puntos = sum(numeros)

# Imprime por pantalla el total de puntos.
print("Los puntos totales son: ", total_puntos)