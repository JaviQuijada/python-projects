'''
class Empleados():
    num_empleados = 0 # Atributo de la clase

    # Creacion del constructor
    # Nombre, cargo y salario --> atributos de instancia
    def __init__(self, nombre, cargo, salario):
        # Datos/////////////
        self.nombre = nombre
        self.cargo = cargo
        self.salario = salario
        Empleados.num_empleados +=1 # Incrementa el contador cuando un empleado se registra.
    
        # COMPORTAMIENTOS//////////////
    def presentarse(self):
        print(f"Hola soy {self.nombre} y ocupo el cargo de {self.cargo}")   

    def aumentar_salario(self, porcentaje):# metodo de una clase
        self.salario *= 1 + porcentaje / 100
        print(f"Nuevo salario de {self.nombre} = {self.salario}")

    @classmethod
    def desde_string(cls, datos_empleados):# metodo de una clase
        nombre, cargo, salario = datos_empleados.split(",")
        return cls(nombre, cargo, float(salario))
    @staticmethod
    def es_festivo(dia):
        festivos = [1, 10, 27]    
        return dia in festivos
    
# Instancia de una clase -- Crear Objeto
empleado1 = Empleados("Javier Quijada", "Programador", 3000) 
empleado2 = Empleados("Lorena Gonzalez", "RRHH", 3500)
# Metodo de clase
empleado3 = Empleados.desde_string("Nayara Quijada,Becaria,1200")

# Metodos de instancia
empleado1.presentarse()
empleado2.presentarse()
empleado3.presentarse()
empleado1.aumentar_salario(10)

# Metodos estaticos
print(Empleados.es_festivo(1))

# Acceder al atributo de clase
print(Empleados.num_empleados)
'''

# -------------ABSTRACION--------------
'''
class Vehiculos:
    def __init__(self, marca, modelo):
        self.marca = marca 
        self.modelo = modelo
        self.encendido = False
        self.velocidad = 0

    def encender(self):
        self.encendido = True
        print("EL vehiculo esta encendido")    

    def apagar(self):
        self.encendido = False
        print("EL vehiculo esta apagado")

    def acalerar(self, incremento):
        if self.encendido:
            self.velocidad += incremento
            print(f"El veicula acelera: {self.velocidad} km/h")  
        else:
            print("No se puede accelerar, el vehiculo esta apagado. Enciada el vehiculo")

    def frenar(self, decremento):
        if self.encendido:
            if self.velocidad - decremento > 0: 
                self.velocidad -= decremento
                print(f"El vehiculo desacelero a {self.velocidad}km/h")
            else:
                self.velocidad = 0
                print("El vehiculo se detuvo")
        else:
            print("El vehiculo esta apagado.")        

vehiculo1 = Vehiculos("mercedes", "Vito")

vehiculo1.encender()
vehiculo1.acalerar(50)
vehiculo1.frenar(25)
vehiculo1.frenar(25)
vehiculo1.frenar(10)
vehiculo1.acalerar(10)
vehiculo1.apagar()
vehiculo1.acalerar(10)
'''

#-----------------ENCASULAMIENTO------------------------

'''
# Atributos privados

class Ejemplo:
    def __init__(self):
        self.__atributo_privado = "Carla"
    def mostrar_atributo(self):
        print(f"El nombre puede ser Tatiana o {self.__atributo_privado}")  


class Ejemplo2:
    def __init__(self):
        self.__atributo_privado = 10
    def get_atributo(self):
        print(f"{self.__atributo_privado*2}")  

valor = Ejemplo()
valor2 = Ejemplo2()
valor.mostrar_atributo()  
valor2.get_atributo()     

# Atributos protegidos

class Ejemplo3:
    def __init__(self):
        self._atributo_protegido = 20

    def get_atributo(self):
        print(self._atributo_protegido)  

valor3 = Ejemplo3()
valor3.get_atributo()
print(valor3._atributo_protegido) # No es la forma correcta aunque se puede 

# Ejemplo de encasulamiento generico

class CuentaBancaria:
    def __init__(self, numero_cuenta, saldo):
        self._numero_cuenta = numero_cuenta # atributo privado
        self. __saldo = saldo # atributo protegido

    def get_saldo(self):
        return self.__saldo

    def depositar(self, monto):
        self.__saldo += monto    

    def retirar(self, monto):
        if self.__saldo >= monto:
            self.__saldo -= monto
        else:
            print("Saldo insuficiente")

# Ejemplo de uso
cuenta = CuentaBancaria("123456", 1500)

print(cuenta._numero_cuenta) 
print(cuenta._CuentaBancaria__saldo) # No es la forma correcta aunque se puede 
# Manera correcta 
saber_saldo = cuenta.get_saldo()
print(saber_saldo)

#Metodos publicos
cuenta.depositar(500)
print(cuenta.get_saldo())
cuenta.retirar(800)
print(cuenta.get_saldo())
'''

#--------------HERENCIA-----------------------
'''
class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def describir(self):
        return f"Este veihuculo es un {self.marca} {self.modelo}"  


class Coche(Vehiculo):
    def __init__(self, marca, modelo, puertas):
        super().__init__(marca, modelo)
        self.puertas = puertas

    def describir(self):
        return f"Este veihuculo es un {self.marca} {self.modelo} con {self.puertas} puertas"   

    
class Camion(Vehiculo):
    def __init__(self, marca, modelo, puertas, carga):
        super().__init__(marca, modelo)
        self.puertas = puertas
        self.carga = carga

    def describir(self):
        return f"Este veihuculo es un {self.marca} {self.modelo} con {self.puertas} puertas y una capacidad de carga {self.carga} kg"

vehiculo1 = Coche("Honda", "Civic", 5)
vehiculo2 = Camion("Pegaso", "Maravilloso", 2, 1500)

print(vehiculo1.describir())
print(vehiculo2.describir())
'''

#-----------------------POLIMORFISMO------------------------

'''
class Figura:
    def area(self):
        pass

class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio 

    def area(self):
        return 3.14 * self.radio**2
    

class Cuadrado(Figura):
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        return self.lado**2
    
def calcular_area(figura):
    return figura.area()

cirdulo = Circulo(5)
cuadrado = Cuadrado(10)        
print(f"Area del circulo: {calcular_area(cirdulo)}")
print(f"Area del cuadrado: {calcular_area(cuadrado)}")
'''