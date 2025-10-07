# String a Lista

'''
Desarrolla un script en Python que dado una cadena de caracteres con la siguiente información: 
nombre, apellido, DNI, código_asignatura, convocatoria, nota1, nota2, nota3 … Por ejemplo: 
David Fernandez 12311267A 43527 2 2.1 4.6 3.4. El script debe crear una lista con esos datos, 
introducirlo en una lista de listas donde se encuentra la información de todos los alumnos e 
imprimir la nota media de los alumnos junto con el DNI.  
Supón ahora que tu input es un string como este:  
‘’'David Fernandez 12311267A 43527 2 9.1 7.6 2.4\n 
Maria Garcia 12316487A 43527 2 7.1 8.6 5.4\n 
Juan Perez 647829236A 43527 2 8.1 8.5 8.4\n ‚’’ 
Reescribe el script para que procese ese input adecuadamente e imprima la nota media y el DNI 
de todos los alumnos en ese string. 
'''
# Crear Base de datos para alumnos (lista) 
base_datos = [["Alvaro", "Gomez", "87654327B", "64782", "1", "7.6", "5.4", "9.3"]]

# Introducimos la cadena con la cual vamos a trabajar
cadena = "David Fernandez 12311267A 43527 2 9.1 7.6 2.4\n \
Maria Garcia 12316487A 43527 2 7.1 8.6 5.4\n \
Juan Perez 64782923A 43527 2 8.1 8.5 8.4\n"

# Agregamos a la base de datos lista independientes por cada alumno
# desglosando los datos de cada cual 
alumnos = cadena.split("\n")
for alumno in alumnos:
    alumno = alumno.strip()
    datos_alumnos = alumno.split()
    if datos_alumnos:
        base_datos.append(datos_alumnos)

# Una vez obtenida la base de datos con la informacion y extructura 
# deseada , prceder a almacenar en variables los datos especificos 
# requeridos por el ejercicio

for datos in base_datos:
    nombre = datos[0] 
    apellido = datos[1]
    dni = datos[2]

# Crear un bucle para obtener las notas de cada estudiante
# y asi poder sacar la media de ellas
    num_notas = 0
    suma_notas = 0
    nota_media = 0
    for i in range(5,len(datos)):
        suma_notas = suma_notas + float(datos[i])
        num_notas = num_notas + 1
    nota_media = suma_notas / num_notas
    print(f"Para el alumno con DNI {dni} tiene una media en sus notas de {nota_media:.2f}")
   
        
