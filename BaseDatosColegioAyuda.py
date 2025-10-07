# Lista de estudiantes
estudiantes = ["Javi", "Lorena", "Nayara"]

# Base de datos para almacenar nombres y sus notas
baseDatos = []

# Recoger las notas de cada estudiante
for estudiante in estudiantes:
    print(f"Ingrese las notas de {estudiante}")
    # Pedir notas y guardarlas en una lista temporal
    deberes = float(input("Nota de deberes: "))
    examenes = float(input("Nota de exámenes: "))
    proyectos = float(input("Nota de proyectos: "))
    notas = [deberes, examenes, proyectos]

    # Añadir el estudiante junto con sus notas a la base de datos
    baseDatos.append([estudiante, notas])

# Mostrar la base de datos
print("\nBase de datos final:")
print(baseDatos)

# Calcular y mostrar la media de cada estudiante
print("\nMedias individuales:")
suma_total_clase = 0
for datos in baseDatos:
    nombre = datos[0]
    notas = datos[1]
    media = sum(notas) / len(notas)
    suma_total_clase += media
    print(f"La media de {nombre} es {media:.2f}")

# Calcular y mostrar la media de la clase
media_clase = suma_total_clase / len(estudiantes)
print(f"\nLa media de toda la clase es: {media_clase:.2f}")
