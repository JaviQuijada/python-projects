#Casa de cambios 
'''1. Crea un script que reciba una cantidad de euros del usuario e imprima por pantalla el 
correspondiente en dólares (considera una tasa de cambio donde 1 EU = 1.2 $)'''
print("¿Cuantos euros tienes?")
euros = float(input())
dolares = euros * 1.2
print("Tienes " + str(dolares) + " dolares.")

''' 2. La casa de cambios se queda un 10% en concepto de ‘tasas de gestión’. Calcula el monto 
recibido, el cambio en dólares, la cantidad que se queda la casa de cambios y la cantidad de 
dólares restante que recibirá el usuario. Imprime el desglose por pantalla formateado de tal 
forma que quede claro para el usuario. '''
pago = (dolares * 10) / 100
dolaresTotal = dolares - pago
print("La casa de cambios se queda " + str(pago) + " dolares en concepto de tasas de gestión.")
print("El monto recibido es " + str(dolaresTotal) + " dolares.")
