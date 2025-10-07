# Importar modulos (numpy)
import numpy as np

# Datos de entrada
datos = np.array([['2022-01-01', 'Componente 1', 'Lote A', 80],
                  ['2022-01-15', 'Componente 1', 'Lote B', 90],
                  ['2022-02-01', 'Componente 2', 'Lote C', 85],
                  ['2022-02-15', 'Componente 2', 'Lote D', 95],
                  ['2022-03-01', 'Componente 1', 'Lote E', 75],
                  ['2022-01-15', 'Componente 2', 'Lote F', 90]])

# Indetifica el tipo de componente con la puntación mas alta
tipos_componentes = datos[:,1]
tipo_unicos = np.unique(tipos_componentes)
calidad = datos[:,3].astype(float)
promedios = np.zeros(len(tipo_unicos))
i = 0

for tipo in tipo_unicos:
    promedios[i] = np.mean(calidad[tipos_componentes == tipo])
    i = i + 1

indice_maximo = np.argmax(promedios)
tipo_mejor_calidad = tipo_unicos[indice_maximo]  

print("El tipo de componente con la puntacion de calidad mas alta es ", tipo_mejor_calidad)

# ¿Cúantos tipos de componentes se fabricarón en cada mes?
fechas = datos[:,0]
meses, counts = np.unique([fecha[5:7] for fecha in fechas], return_counts= True)
for i in range(len(meses)):
    print("mes", meses[i], "Cantidad producida", counts[i])

# Puntuación de calidad promedio de cada uno de los componentes 
promedio_por_tipo = np.zeros(len(tipo_unicos))
for i in range(len(tipo_unicos)):
    promedio_por_tipo[i] = np.mean(calidad[tipos_componentes == tipo_unicos[i]])
    print("La puntación promedio de calidad para el ", tipo_unicos[i], "es:", promedio_por_tipo[i])

print("-------------------------------------------------------------------------------")
# Puntuación de calidad promedio de cada uno de los componentes (sin mas de dos decimales)
for i in range(len(tipo_unicos)):
    promedio_por_tipo[i] = round(np.mean(calidad[tipos_componentes == tipo_unicos[i]]), 2)
    print("La puntuación promedio de calidad para el", tipo_unicos[i], "es:", promedio_por_tipo[i])

