# Ttriangulo

''' En una obra es necesario construir para el tejado de una casa una estructura triangular con tres 
piezas. El ingeniero se pregunta si dadas la largura de las piezas que ha recibido podrá construir 
este estructura. Crea un script que dados tres longitudes indique si podría construirse un triangulo 
con esas piezas.
 (Pista: la suma de dos piezas tiene que ser mayor que el lado restante. Esto debe ser así para 
todas las posibles combinaciones)'''
print ("Introduce las longitudes de las tres piezas")
lado1 = float(input("Introduce la longitud de la primera pieza: "))
lado2 = float(input("Introduce la longitud de la segunda pieza: "))     
lado3 = float(input("Introduce la longitud de la tercera pieza: "))
if lado1 + lado2 > lado3 and lado1 + lado3 > lado2 and lado2 + lado3 > lado1:
    print ("Se puede construir un triángulo con estas piezas")
else:
    print ("No se puede construir un triángulo con estas piezas")
    