# LISTA DE TAREAS
''' 
Crea una clase "ListaTareas" que contenga una lista de tareas pendientes. 
Implementa métodos para agregar una tarea, marcar una tarea como 
completada y mostrar todas las tareas
'''

# Crar una clase llamad ListaTareas.
class ListaTareas:
    def __init__(self):
        self.tareas_pendientes = []

    # Definir metodos (agregar tareas , marcar tarea y mostrar tareas)
    def agregar_tarea(self, descripcion):# Agrega una nueva tarea a la lista de tareas pendientes
        nueva_tarea = {"descripcion": descripcion, "completada": False}  
        self.tareas_pendientes.append(nueva_tarea)  
        print(f"Tarea agregada: '{descripcion}'")

    def marcar_tarea(self, indice):# Maraca una tarea como realizada o no (True or False)
        if 0 <= indice < len(self.tareas_pendientes):
            self.tareas_pendientes[indice]["completada"] = True
            print(f"Tarea marcada como completada: '{self.tareas_pendientes[indice]['descripcion']}")
        else:
            print("Indice invalido")

    def mostrar_tareas(self):# Muestra las tareas realizadas con "OK" y no realizadas con "NO"
        if not self.tareas_pendientes:
            print("No hay tareas pendientes.")
            return 
        for i, tarea in enumerate(self.tareas_pendientes):
            estado = "OK" if tarea["completada"] else "NO"  
            print(f"{i}. {tarea['descripcion']} - {estado}")     

# Ejemplo de uso 
lista = ListaTareas()
lista.agregar_tarea("Estudiar para el examen")
lista.agregar_tarea("Hacer la compra")
lista.mostrar_tareas()
lista.marcar_tarea(0)
lista.mostrar_tareas()                

# Ejemplo de uso interveniendo usuario 
while True:
    print("\nEsta es tu lista de tareas pendientes:")
    lista.mostrar_tareas()
    print("-" * 20)
    print("¿Qué deseas realizar?")
    print("1. Agregar una nueva tarea")
    print("2. Marcar una tarea realizada")
    print("3. Mostrar tareas")
    print("4. Salir")

    opcion = input("Seleccione una opcion (1,2,3,4) ")
    if opcion == "1":
        tarea = str(input("Ingresa una nueva tarea: "))
        lista.agregar_tarea(tarea)
    elif opcion == "2":
        try:
            indice = int(input("Seleccione el indice de la tarea a marcar: ")) 
            lista.marcar_tarea(indice) 
        except ValueError:
            print("Por favor ingrese un número válido.")    
    elif opcion == "3":
        print("Estas son tus tareas: ")
        lista.mostrar_tareas()
    elif opcion == "4":
        print("Adios") 
        break

    else:
        print("Opcion no valida. Intentelo de nuevo.") 