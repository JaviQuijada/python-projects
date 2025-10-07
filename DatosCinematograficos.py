import sys
print(sys.executable)

# Datos Cinematográficos

'''
Supongamos que tienes un conjunto de datos de películas que contiene información 
sobre su título, género, duración, año de lanzamiento y calificación. Quieres analizar 
estos datos para determinar cuál es el género de película más popular, cuántas películas 
se lanzaron en cada década y cuál es la duración promedio de cada género de película.
'''
# Importar biblioteca numpy
import numpy as np

# Crear Array con datos peliculas (Nº Pelicula, Genero, Duracción, Año de lanzamiento, Puntuación)
peliculas = np.array([
    ["Peli 1", "Comedia", 120, 1990, 8.5],
    ["Peli 2", "Acción", 110, 2005, 7.8],
    ["Peli 3", "Drama", 95, 2010, 6.9],
    ["Peli 4", "Comedia", 100, 1985, 7.5],
    ["Peli 5", "Acción", 130, 2015, 8.1],
    ["Peli 6", "Drama", 115, 2000, 6.7],
    ["Peli 7", "Comedia", 90, 1995, 8.2],
    ["Peli 8", "Acción", 105, 2010, 7.4],
    ["Peli 9", "Drama", 125, 1980, 6.8],
    ["Peli 10", "Comedia", 95, 2000, 8.0]
])

# Averigua cual es el genero de peliculas mas popular.
    # Agrupar generos de peliculas 
generos, conteos = np.unique(peliculas[:,1], return_counts=True)
    # Sacar el conteo segun su genero 
#print(generos)    
#print(conteos)    
conteos_ordenado = np.argsort(conteos)[::-1]
#print(conteos_ordenado)
genero_popular = generos[conteos_ordenado[0]]
print("\n El genero mas popular ha sido el genero de", genero_popular)
print("-------------------------------------------------------------")
# Averiguas cuantas peliculas se lanzaron en cada decada. 
    #Lo primero es hacer una lista o array sacando solo
    #los datos de los años y redondeando a las decadas 
decadas = np.unique(peliculas[:,3].astype(int) // 10 * 10)
    #Contar las peliculas de cada dcada 
print("\n Peliculas producidas según su decada")
print("---------------------------------------")
conteos_decadas = []
for decada in decadas:
    conteo = np.count_nonzero((peliculas[:,3].astype(int) >= decada) & (peliculas[:,3].astype(int) < decada + 10))  
    conteos_decadas.append(conteo) 
    print("En la decada", decada, "se crearon", conteo, "peliculas")

 
# Averigua cual es el tiempo promedio de duración de cada genero.
print("\n La duración media segun genero es la siguiente:")
print("--------------------------------------------------")
todos_generos = peliculas[:,1]
duraciones = peliculas[:,2]
duracion_media = np.zeros(len(generos))
for i in range(len(generos)):
    #Calcular la duración media
    duracion_media[i] = np.mean(duraciones[todos_generos == generos[i]].astype(float))
    print("La duración media del genero", generos[i], "es de:", duracion_media[i], "minutos" )

#Hacer que el resultado de las duraciones media solo contenga 2 decimales , para su mejor lectura 
print("\n duraciones media con tan solo 2 decimales")
print("--------------------------------------------")
for i in range(len(generos)):
    # Calcular la duración media con 2 decimales
    duracion_media[i] = round(np.mean(duraciones[todos_generos == generos[i]].astype(float)), 2)
    print("La duración media del genero", generos[i], "es de:", duracion_media[i], "minutos" )

