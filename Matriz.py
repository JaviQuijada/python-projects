# Matriz

'''
Crea un script que dada una lista de listas M (numérica), identifique si se trata de una matriz y en 
ese caso imprima dos listas correspondientes a: 
1. La fila cuyos elementos suman el máximo 
2. La columna cuyos elementos suman el máximo 
Si no se trata de una matriz devolverá dos listas vacías. 
Por ejemplo: 
M1=[[2,5,3],[6,1,8],[7,5,4]]  devolverá: L1 = [7,5,4] y L2 = [2,6,9,7] 
M2 = [[4,2,3],[4,5],[6,8,2]] devolverá: L1 = [] y L2 = [] 
(Nota: Definimos matriz como una lista de listas donde todas las listas internas tienen el mismo 
numero de objetos) 
'''

# Crear lista.
M = [[7, 5, 4],
     [6, 1, 8],
     [2, 5, 3]]

# Verificar si la lista es una matriz.
numColumnas = len(M[0])
numFilas = len(M)
matriz = all(len(fila) == numColumnas for fila in M)  # Verifica si todas las filas tienen la misma longitud

# Inicializar listas para los resultados
filaMayor = []
columnaMayor = []

# Si es una matriz, calcular la fila y la columna con la mayor suma
if matriz:
    # Encontrar la fila con la mayor suma
    sumaFilas = 0
    for fila in M:
        sumaActual = sum(fila)
        print(f"{fila} {sumaActual}")  # Mostrar la fila con su suma
        if sumaActual > sumaFilas:
            sumaFilas = sumaActual
            filaMayor = fila  # Guardar la fila con mayor suma

    print(f"La fila mayor es: {filaMayor} Con un total de: {sumaFilas}")

    # Encontrar la columna con la mayor suma
    sumaColumnas = [0] * numColumnas  # Lista para almacenar sumas de cada columna
    columnas = [[fila[j] for fila in M] for j in range(numColumnas)]  # Extraer cada columna

    for j, columna in enumerate(columnas):
        sumaColumnas[j] = sum(columna)
        print(f"{columna} {sumaColumnas[j]}")  # Mostrar la columna con su suma

    # Obtener la columna con la mayor suma
    maxSumaColumna = max(sumaColumnas)
    indiceMaxColumna = sumaColumnas.index(maxSumaColumna)
    columnaMayor = columnas[indiceMaxColumna]

    print(f"La columna mayor es: {columnaMayor} Con un total de: {maxSumaColumna}")

else:
    print("No es una matriz válida.")

