#REGISTRO DE ASISTENCIAS:
''' 
Eres un profesor y deseas realizar un seguimiento de la asistencia de tus 
estudiantes a lo largo del semestre. Cada estudiante tiene un nombre y 
una lista de fechas en las que asistió a clases. Implementa un programa 
en Python que utilice un diccionario para almacenar la información de las 
asistencias. El programa debe permitir registrar la asistencia de los 
estudiantes, agregar nuevas fechas de asistencia y mostrar la lista de 
estudiantes y las fechas en las que asistieron.
'''
# Crea un diccionario vacio
asistencias = {}

# Registrar aisitencias de estudiantes
asistencias["Estudiante1"] = ["2022-01-01", "2022-01-03", "2022-01-05"]
asistencias["Estudiante2"] = ["2022-01-03", "2022-01-08", "2022-01-10"]
asistencias["Estudiante3"] = ["2022-01-12", "2022-01-18", "2022-01-20"]

# Aregar nuevas fechas para un estudiante existente
asistencias["Estudiante1"].append("2022-01=07")
asistencias["Estudiante2"].append("2022-01=22")

# Mostrar por pantalla lista de estudiantes y las fecahas que asistieron
print("Registro de asistencias")
for estudiantes, fechas in asistencias.items():
    print("Estudiante: ", estudiantes)
    print("Asistencias:", ", " .join(fechas))
    print("")
