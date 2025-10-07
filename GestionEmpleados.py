#GESTIÓN DE EMPLEADOS:
''' 
Imagina que eres el gerente de recursos humanos de una empresa y 
necesitas gestionar la información de los empleados. Cada empleado 
tiene un nombre, salario y departamento al que pertenece. Implementa 
un programa en Python que permita agregar nuevos empleados, 
actualizar el salario de un empleado existente, mostrar la lista completa 
de empleados y calcular el promedio salarial por departamento.
'''

# Crear una diccionario vacio para el listado de empleados 
empleados = {}

# Imprimir por pantallas las opciones al usuario
continuar = True
while continuar:
    print("1. Agregar empleado")
    print("2. Actializar salariio de empleados")
    print("3. Mostrar la lista de empleados")
    print("4. Calcular promedio salarial por departamento")
    print("5. Salir")
    # Leer la elección del usuario
    opcion = input("\n Seleccione una opción ")
    # Agregar empleado
    if opcion == "1":
        nombre = input("Ingrese el nombre del empleado: ")
        salario = float(input("Ingrese salario de empleado: "))
        departamento = input("Ingrese el departamento del empleado: ")

        empleados[nombre] = {
            "salario": salario,
            "departamento": departamento
        }
        print("\n Empleado añadido correctamente")

    # Actualizar salario empleados   
    elif opcion == "2":
        nombre = input("Ingrese el nombre del empleado: ")
        # Comprobar la existencia de empleado
        if nombre in empleados:
            # Pedimos nuevo salario 
            nuevo_salario = float(input("Ingrese el nuevo salario: "))
            # Actualizamos salario de empleado
            empleados[nombre]["salario"] = nuevo_salario
            print("Salario actualizado correctamente")
            # Si no encuentra el empleado en la base de datos
        else:
            print("Empleado no encontrado")
    elif opcion == "3":
        print("\n Lista se empleados: ") 
        print("-----------------------")    
        for nombre, datos_empleado in empleados.items():
            salario = datos_empleado["salario"]
            departamento = datos_empleado["departamento"]
            print(f"Nombre: {nombre}, Salario: {salario}, Departamento: {departamento}")

    # Calcular el promedio salarial        
    elif opcion == "4":
        departamento = input("Ingrese el departamento: ")
        # Inicializar variables
        contador = 0
        total_salario = 0
        # Recorremos los datos de los empleados en los valores del diccionario
        for datos_empleados in empleados.values():
            if datos_empleado["departamento"] == departamento:
                total_salario = total_salario + datos_empleado["salario"]
                contador = contador + 1

        # Si hay empleados en el departamento calculamos el promedio
        if contador > 0:
            promedio_salario = total_salario / contador
            print(f"Promedio salarial del departamento {departamento}: {promedio_salario}")
        # Si no hay empleados en el departamento lo indicamos.    
        else:
            print(f"No hay empleados en el departamento {departamento}")    
    # Opcion para poder salir del programa        
    elif opcion == "5":
        print("Cerrando programa")
        continuar = False
    # Crear la opcion en la cual pueda identificar si el usuario introduce mal la opción     
    else:
        print("La seleccion es invalida , vuelva a seleccionar una opción")            