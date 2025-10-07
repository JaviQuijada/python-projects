#ADMINISTRACION DE PROYECTOS: 

'''
Eres un gerente de proyectos y necesitas un programa para administrar 
las tareas y responsabilidades de tu equipo. Cada tarea tiene un nombre, 
una descripción y un responsable asignado. Implementa un programa en 
Python que utilice un diccionario para almacenar la información de las 
tareas. El programa debe permitir agregar nuevas tareas, asignar 
responsables a las tareas existentes, actualizar las descripciones de las 
tareas y mostrar la lista completa de tareas y responsables. 
'''

#Crear un dicionario de diccionario vacio
proyecto_Obra = {}

print("REGISTRO DE ASIGNACION DE TAREAS EN OBRA")
print("----------------------------------------")
nueva_tarea = True
respuesta = ""
while nueva_tarea :
    # introduce una tarea
    tarea = input("Introduce el nombre de la tarea: ")
    # introduce una descripcion de la tare 
    descripcion = input("introduce una descripcion de la tarea: ")
    # introduce un responsable para la tarea 
    nombre = input("Asigna un nombre para dicha tarea: ")

    # Agregar inforacion a diccionario
    proyecto_Obra [tarea] = {descripcion: nombre}
    
    respuesta = input("¿Quieres agregar una nueva tarea? (si/no) ").lower()
    if respuesta == "si":
        nueva_tarea = True
    else:
        nueva_tarea = False    

for tarea, descripcion in proyecto_Obra.items():
    print(tarea)
    print(descripcion)
    print("")
