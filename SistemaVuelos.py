# SISTEMA DE RESERVAS DE VUELOS 
'''
Imagina que estás desarrollando un sistema de reservas de vuelos para una 
aerolínea. Crea un sistema de clases que permita a los usuarios realizar 
reservas de vuelos. Aquí tienes una posible estructura:- Clase base: `Vuelo`
  - Atributos: número de vuelo, origen, destino, capacidad máxima, lista de 
pasajeros
  - Métodos: agregar pasajero, verificar disponibilidad de asientos- Clase derivada: `VueloEspecial` (hereda de `Vuelo`)
  - Atributos adicionales: motivo del vuelo especial (por ejemplo, vacaciones, 
trabajo)
 Resuelve el problema creando instancias de estas clases y realizando 
reservas para diferentes vuelos y tipos de vuelos especiales.
'''
# - Clase base: `Vuelo`
    #- Atributos: número de vuelo, origen, destino, capacidad máxima, lista de 
    #pasajeros
class Vuelo:
    def __init__(self, num_vuelo, origen, destino, capacidad):
        self.num_vuelo = num_vuelo
        self.origen = origen
        self.destino = destino
        self.capacidad = capacidad
        self.pasajeros = []


#- Métodos: agregar pasajero, verificar disponibilidad de asientos
    def agregar_pasajero(self, pasajero):
        if len(self.pasajeros) < self.capacidad:
            self.pasajeros.append(pasajero)
            print(f"Pasajero {pasajero} agregado al vuelo {self.num_vuelo}")
        else:
            print("No hay asientos disponibles en este vuelo ")    

    def disponibilidad(self):
        return(self.capacidad - len(self.pasajeros))        


#- Clase derivada: `VueloEspecial` (hereda de `Vuelo`)
    #- Atributos adicionales: motivo del vuelo especial (por ejemplo, vacaciones, 
    #trabajo)    
class VueloEspecial(Vuelo):
    def __init__(self, num_vuelo, origen, destino, capacidad, motivo):
        super().__init__(num_vuelo, origen, destino, capacidad) 
        self.motivo = motivo



# Ejemplo de uso 
vuelo_normal = Vuelo("Ua30", "AGP", "NY", 200)      
vuelo_normal.agregar_pasajero("Javi")  

print("verificar disponibilidad", vuelo_normal.disponibilidad())

vuelo_especial = VueloEspecial("Ua31", "MAD", "BCN", 150, "Vacaciones")
vuelo_especial.agregar_pasajero("Lorena")
print("Asientos disponibles en el vuelo especial", vuelo_especial.disponibilidad())
print("Motivo del vuelo especial", vuelo_especial.motivo)