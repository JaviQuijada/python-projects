''' Una compañía de automóviles vende tres tipos de coche: RBM Serie 1, RMB Serie plus, RBM 
todoterreno. Cada uno de estos coches tiene un precio de venta y el vendedor recibe una 
comisión diferente por cada tipo de coche que ha vendido.'''

# Suponga que los precios y las comisiones son:
''' Suponga que los precios y las comisiones son:
 RBM Serie 1: 
precio: 20.000 EU, comisión: 3%
 RMB Serie plus: 
precio: 35.000 EU, comisión: 5%
 RBM todoterreno: 
precio: 60.000 EU, comisión: 7%'''

''' Crea un programa donde el usuario introduzca el numero de coches vendidos de cada tipo ese 
mes  y que le devuelva la cantidad en euros a comisionar ese mes.'''
print("¿Cuantos coches RBM Serie 1 has vendido?")
cochesSerie1 = int(input())
print("¿Cuantos coches RMB Serie plus has vendido?")
cochesSeriePlus = int(input())
print("¿Cuantos coches RBM todoterreno has vendido?")
cochesTodoTerreno = int(input())
precioSerie1 = 20000
precioSeriePlus = 35000
precioTodoTerreno = 60000
comisionSerie1 = 3
comisionSeriePlus = 5
comisionTodoTerreno = 7
comisionTotal = (cochesSerie1 * precioSerie1 * comisionSerie1 / 100) + (cochesSeriePlus * precioSeriePlus * comisionSeriePlus / 100) + (cochesTodoTerreno * precioTodoTerreno * comisionTodoTerreno / 100)
print("La cantidad a comisionar este mes es de " + str(comisionTotal) + " euros.")
