import sys
print("Ejecutando con:", sys.executable)


# Base de datos de un colegio

'''Trabajas en colegio y estas encargado de mantener un seguimiento de las notas de los 
estudiantes de un clase. En tu base de datos tienes una lista con los nombres de los estudiantes y 
para cada estudiante debes guardar sus notas provenientes de deberes, exámenes y proyectos. 
También necesitas calcular a nota media de cada estudiante y la nota media de la clase al 
completo. 
Pista: Para resolver este problema puedes usar una lista anidada donde guardes las notas para 
cada estudiante. Entonces puedes usar un bucle para recorrer la lista de listas y calcular la nota 
media de cada estudiante. También puedes usar otro bucle para calcular la nota media de toda la 
clase.  '''

# Crear una lista que cotenga los estudiantes.
estudiantes = ["Javi","Lorena","Nayara"]
# Crear una lista vacia para la base de datos
baseDatos = []
# Crear una lista de notas para ir agregando notas 
# introducidas por el usuario y esta que forme parte de la base de datos.

# Otra manera de hacerlo.
for estudiante in estudiantes:
    print(f"Ingrese las notas de {estudiante}")
    # Pedir notas y guardarlas en una lista temporal
    deberes = float(input("Nota de deberes: "))
    examenes = float(input("Nota de exámenes: "))
    proyectos = float(input("Nota de proyectos: "))
    notas = [deberes, examenes, proyectos]

    baseDatos.append([estudiante,notas])
print("\nBase de datos final:")
for estudiante, notas in baseDatos:
    print(f"{estudiante}: {notas}")

# Sacar media de las notas de cada estudiante
print("\nMedias individuales:")
suma_total_clase = 0
for datos in baseDatos:
    nombre = datos[0]
    notas = datos[1]
    media = sum(notas) / len(notas)
    suma_total_clase += media
    print(f"La media de {nombre} es {media :.2f}")

# Sacar la media de todas las notas 
# para calcular la media de la clase  
  
media_clase = suma_total_clase / len(estudiantes)
print(f"\nLa media de toda la clase es: {media_clase :.2f}")



    