# Arrays 2D
'''
9. Crea un arrays lleno de 1s con una longitud dada por el usuario
'''
# Importar la biblioteca numpy
import numpy as np
# Pedir a usuario la dimension del array.
dimension = int(input("Introduce la dimensión deseada para el array ")) 
array = np.zeros(dimension)
# Indicar que los elementos sean todos 1
array[:] = 1
'''
 10.Cambia la forma del array para que tenga una estructura de tipo (filas, columnas)
'''
array = array.reshape((3,3))
'''
 11.Crea una “matriz identidad” con la misma forma que el array anterior (filas, columnas)
'''
matriz_identidad = np.random.randint(1, 10, size=9)
matriz_identidad = matriz_identidad.reshape((3,3))
print("Primera array: \n", array)
print("Array Matriz identidad: \n", matriz_identidad)

'''
 12.Concatena ambas estructuras horizontalmente y verticalmente 
'''
array_concatenada = np.vstack((array, matriz_identidad))
print("Esta es la array concatenada \n", array_concatenada)