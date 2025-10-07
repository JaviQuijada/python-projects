# tarjeta de credito

'''Crea un script que reciba como input un número de tarjeta de crédito e imprima por pantalla todos 
los caracteres en forma de asterisco salvo los últimos cuatro. Si por ejemplo el número de tarjeta 
es 1234 2345 3456 5678, el output deberá ser **** **** **** 5678.'''
print("Introduce tu número de tarjeta de crédito")
tarjeta = input()
tarjeta_oculta = "*" * (len(tarjeta) - 4) + tarjeta[-4:]
print(tarjeta_oculta)