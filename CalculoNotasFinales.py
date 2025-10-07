# Calculo de notas finales.
'''
Supongamos que tienes un conjunto de calificaciones de un grupo de estudiantes en un 
curso. Cada estudiante tiene cuatro calificaciones: dos exámenes, un trabajo final y una 
participación en clase. Quieres calcular la nota final de cada estudiante, donde los 
exámenes valen un 30% cada uno, el trabajo final vale un 30% y la participación en clase 
vale un 10%. Para ello, puedes usar NumPy para crear un array de 4 columnas y n filas, 
donde n es el número de estudiantes. Cada columna representa una de las calificaciones 
y cada fila representa un estudiante. Luego, puedes usar operaciones de NumPy para 
calcular la nota final de cada estudiante y almacenarla en un nuevo array de una sola 
columna.
'''
#Importar numpy de la biblioteca
import numpy as np

#Pedir un numero de estudiantes 
n = int(input("Introduce el número de estudiantes: "))

#Crear una lista para guardar los datos
datos = []

#Conseguir datos por cada estudiante 
for i in range(n):
    examen1 = float(input("Introduce nota de primer examen: "))
    examen2 = float(input("Introduce nota del segundo examen: "))
    trabajo = float(input("Introduve nota de trabajo: "))
    participacion = float(input("Introduce nota de participación en clase: "))
    datos.append([examen1,examen2,trabajo,participacion])

#Convertirlos datos en un array con Numpy
clasificaciones = np.array(datos)

#Añadir porcentajes en otra array diferente
porcentajes = np.array([0.3,0.3,0.3,0.1])

#Calcular nota final de cada estudiante 
#usar una funcion de Numpy para el calculo (multiplicación matricial)
notas_finales = np.matmul(clasificaciones,porcentajes)

# Reflejar por pantalla los resultados 
print("\nNotas finales de los estudiantes:")
for i, nota in enumerate(notas_finales):
    print(f"Estudiante {i + 1}: {nota:.2f}")