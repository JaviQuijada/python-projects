# Arrays 1D parte 2
'''
1. Crea un array con 15 números enteros aleatorios entre 1 y 100
'''
#Improtamos numpy desde la biblioteca
import numpy as np
#Asignamos numeros aleatorios del 1 al 100 con un total de 15 números
array = np.random.randint(1, 101, size=15)
print("Array creada: \n", array)

''' 
2. Multiplica todos los elementos del array usando un bucle y después usando un 
método de numpy. Compara los resultados
'''
#Multiplicación de los numeros uasando un bucle 
resultado = 1
for num in array:
    resultado *= int(num)
print("\nResultado de la multiplicación: \n", resultado)   
#Multiplicación usando la función de numpy
result_multi = np.prod(array) 
print("El resultado de la multiplicación usando función numpy es: \n", result_multi)

'''
3. Crea otro array con 15 números decimales aleatorios entre 0 y 1
'''
array1 = np.random.uniform(0, 1, size=15)
array2 = np.round(array1,2)
print("\n Array creada con decimales: \n", array2)

'''
4. Suma los elementos de ambos arrays elementos por elemento. Resuélvelo usando un 
operador y después con una función de numpy 
'''
#Suma sin funcion de numpy.
sumaArray = array + array2
print("\n Esta es la suma sin función de numpy: \n", sumaArray)
#Suma con función de numpy
sumaFuncion = np.add(array,array2)
print("\n Esta es la suma con función numpy: \n", sumaFuncion)

'''
 5. Ahora réstalos. Resuélvelo usando un operador y después con una función de numpy 
 '''
#Resta sin funcion de numpy.
restaArray = array - array2
print("\n Esta es la resta sin función de numpy: \n", restaArray)
#Resta con función de numpy
restaFuncion = np.subtract(array,array2)
print("\n Esta es la resta con función numpy: \n", restaFuncion)

'''
6. Haz lo mismo con la multiplicación elemento por elemento. Usa un operador y 
después con una función de numpy 
'''
#Multiplicación sin funcion de numpy.
multiArray = array * array2
print("\n Esta es la multiplicación sin función de numpy: \n", multiArray)
#Multiplicación con función de numpy
multiFuncion = np.multiply(array,array2)
print("\n Esta es la mutiplicación con función numpy: \n", multiFuncion)

'''
7. Encuentra el valor más alto del primer array que has creado. 
'''
valor_max = array.max()
print("\n El valor maximo de la primera array es: \n", valor_max)

'''
8. Calcula la media (mean), la mediana (median) y al deviación estandar (standard 
deviation) de los arrays  (Nota: No nos importa el significado matemático de estos 
valores, lo importante es que encuentres que función de numpy necesitas. Puedes 
hacer la búsqueda en castellano o en inglés, aunque en inglés muchas veces suele 
haber más resultados).'''
#La media 
media_array = array.mean()
print("\n La media del array es: \n", media_array)
#La mediana
mediana_array = np.median(array)
print("\n La mediana de la array es: \n", mediana_array)
#La derivacion estandar
dev_stand = np.std(array)
print("\n La desviación estandar de la array es: \n", dev_stand)