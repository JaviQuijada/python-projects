# Analisis de daros climaticos
'''
Supongamos que tienes un conjunto de datos de clima que contiene información sobre la 
temperatura, la humedad y la presión atmosférica en una ciudad durante un año. Quieres 
analizar estos datos para determinar cuál fue la temperatura promedio de cada mes, cuál 
fue la humedad promedio y la presión atmosférica promedio durante todo el año. Para 
ello, puedes usar NumPy para cargar los datos en un array de 3 columnas y n filas, donde 
n es el número de mediciones. Luego, puedes usar operaciones de NumPy para filtrar los 
datos por mes y calcular las medias de temperatura, humedad y presión atmosférica 
correspondientes.
'''
import numpy as np 
# Datos clima
clima = np.array([
    [20, 70, 1009, 1],
    [21, 60, 1011, 1],
    [22, 40, 1010, 1],
    [18, 75, 1012, 2],
    [21, 60, 1008, 3],
    [22, 65, 1008, 3],
    [25, 60, 1010, 4],
    [27, 49, 1007, 5],
    [29, 50, 1007, 5],
    [28, 51, 1007, 5],
    [30, 45, 1005, 6],
    [10, 30, 1005, 6],
    [32, 40, 1002, 7],
    [33, 35, 1001, 8],
    [31, 45, 1003, 9],
    [30, 42, 1001, 9],
    [29, 42, 1002, 9],
    [35, 43, 1001, 9],
    [28, 50, 1006, 10],
    [25, 60, 1010, 11],
    [27, 59, 1012, 11],
    [24, 58, 1011, 11],
    [22, 70, 1011, 12]
])

# Calcula la temperatura promedio por mes 
meses = clima[:,3]
temperatura = clima[:,0]
humedad = clima[:,1]
presion = clima[:,2]
temp_mes = np.zeros(12)
humedad_mes = np.zeros(12)
presion_mes = np.zeros(12)

# Recorrer  lo valores por cada mes (temperaturas)
for i in range(12):
    temp_mes[i] = np.mean(temperatura[meses == i+1])
    # Imprimir los resultados
    print("La temperatura promedio en el mes", i+1, " fue de", temp_mes[i], "grados")
print("---------------------------------------")
    # Recorrer  lo valores por cada mes (humedad)
for i in range(12):
    humedad_mes[i] = np.mean(humedad[meses == i+1])
    # Imprimir los resultados
    print("La humedad promedio en el mes", i+1, " fue de", humedad_mes[i])
print("---------------------------------------")

    # Recorrer  lo valores por cada mes (presión)
for i in range(12):
    presion_mes[i] = np.mean(presion[meses == i+1])
    # Imprimir los resultados
    print("La presion promedio en el mes", i+1, " fue de", presion_mes[i], "bar")