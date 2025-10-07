

#---------HERENCIA MULTIPLE------------
'''
# Ejemplo1

class Animal:
    def __init__(self,nombre):
        self.nombre = nombre

    def hacer_sonidos(self):
        pass


class Conejo(Animal):
    def hacer_sonidos(self):
        return "Hola soy un conejo"


mi_conejo = Conejo("Bud Buny")
print(mi_conejo.nombre)
print(mi_conejo.hacer_sonidos())

# Ejemplo2

class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def conducir(self):
        return "run run"

   
class Persona(Vehiculo,Animal):
    def __init__(self, nombre, marca, modelo):
        Vehiculo.__init__(self, marca, modelo)
        Animal.__init__(self,nombre)

    def presentarse(self):
        return f"Soy {self.nombre}, conduzco un {self.marca} {self.modelo}"    
    
persona1 = Persona("Juan", "Toyota", "Corolla") 
print(persona1.presentarse())
print(persona1.conducir()) 
print(persona1.hacer_sonidos())
'''
#-----------------------COHESION--------------

class Usuario:
    def __init__(self, nombre, email):
        self.nombre = nombre
        self.email = email


class GestorCorreo:

    def enviar_correo(self, destinatario , asunto, mensaje):
        print(f"Enviando correo a {destinatario} con asunto {asunto} y mensaje: {mensaje}")    


class RegistroAcciones:
    def guardar_registro(self, accion):
        print(f"Guaradando registro de accion {accion}")  


class GestorUsuario:
    def __init__(self, gestor_correo, registro_accion):
        self.usuarios = []
        self.gestor_correo = gestor_correo
        self.registro_accion = registro_accion

    def agregar_usuario(self, nombre, email):
        usuario = Usuario(nombre, email)
        self.usuarios.append(usuario)
        self.gestor_correo.enviar_correo(usuario.email, "Asunto: registro # 3", "Gracias por registrarte")       
        self.registro_accion.guardar_registro(f"Registro de usuario:  {usuario.nombre}")    


gestor_correo = GestorCorreo()
registro_accion = RegistroAcciones()
gestor_usuario = GestorUsuario(gestor_correo, registro_accion)
gestor_usuario.agregar_usuario("Juan", "juan@example.com")
                
        

