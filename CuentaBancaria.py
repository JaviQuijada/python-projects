# CUENTA BANCARIA
''' 
Crea una clase "CuentaBancaria" con atributos como número de cuenta y 
saldo. Implementa métodos para depositar y retirar dinero, y muestra el 
saldo actual.
'''

# Crear una clase llamada CuentaBancaria.
class CuentaBancaria:
    def __init__(self, num_cuenta, saldo): #Agregamos atributos de número cuenta y de saldo
        self.num_cuenta = num_cuenta
        self.saldo = saldo
        self.ingreso = 0
        self.extraccion = 0
    # Incluimos metodos para ingresar o sacar dinero
    def ingresar(self, ingreso):
        self.saldo += ingreso
        print(f"\nHas hecho un ingreso de {ingreso} Euros")
    def extraer(self, extraccion):
        if self.saldo >= extraccion:
            self.saldo -= extraccion
            print(f"\nHas sacado {extraccion} Euros")
        else:
            print("Saldo insuficiente.")    
    # Metodo para consulta de saldo
    def consulta(self):
        print("Tu saldo actual de la cuenta :", self.num_cuenta, "es de: ", self.saldo, " Euros")    

# Creamos un scrip para el uso de la clase 

mi_cuenta = CuentaBancaria("5434-6543-8765-9874", 1500) 
mi_cuenta.consulta()           
mi_cuenta.ingresar(500)
mi_cuenta.consulta()           
mi_cuenta.extraer(200)
mi_cuenta.consulta()

# Creamos un scrip para el uso de la clase interactuando con el usuario 
while True:
    print("\nHola Bienvenido a tu cuenta:")
    print(f"{mi_cuenta.num_cuenta} con saldo {mi_cuenta.saldo} Euros")
    print("-" * 20)
    print("¿Qué deseas realizar?")
    print("1. Ingresar dinero")
    print("2. Sacar dinero")
    print("3. Consultar saldo")
    print("4. Salir")

    opcion = input("Seleccione una opcion (1,2,3,4) ")
    if opcion == "1":
        ingreso = int(input("Selecciona la cantidad a ingresar "))
        mi_cuenta.ingresar(ingreso)
    elif  opcion == "2":
        extraccion = int(input("Seleccione la cantidad a retirar "))  
        mi_cuenta.extraer(extraccion)  
    elif opcion == "3":
        mi_cuenta.consulta()
    elif opcion == "4":
        print("Adios") 
        break

    else:
        print("Opcion no valida. Intentelo de nuevo.")    