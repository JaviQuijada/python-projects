#Olimpiadas
'''En la competición de skeleton de las olimpiadas de invierno hay tres finalistas. El cronómetro mide 
los siguientes tiempos:
Hannah Neise:   8 minutos 3 segundos y 10 centésimas
 Jackie Narracott:  12 minutos 7 segundos y 8 centésimas
 Kimberley Bos:   9 minutos 14 segundos y 3 centésimas'''

# 1. Crea un script que pida los tiempos por pantalla para cada uno de los finalistas 
print("¿Cual es el tiempo de Hannah Neise?")
minutosHannah = int(input("Minutos: "))
segundosHannah = int(input("Segundos: "))
centesimasHannah = int(input("Centesimas: "))
print("¿Cual es el tiempo de Jackie Narracott?")
minutosJackie = int(input("Minutos: "))
segundosJackie = int(input("Segundos: "))
centesimasJackie = int(input("Centesimas: "))
print("¿Cual es el tiempo de Kimberley Bos?")
minutosKimberley = int(input("Minutos: "))
segundosKimberley = int(input("Segundos: "))
centesimasKimberley = int(input("Centesimas: "))

#2. Convierte los tiempos de minutos-segundos-centésimas a segundos
segundosHannahTotal = (minutosHannah * 60) + segundosHannah + (centesimasHannah / 100)
segundosJackieTotal = (minutosJackie * 60) + segundosJackie + (centesimasJackie / 100)
segundosKimberleyTotal = (minutosKimberley * 60) + segundosKimberley + (centesimasKimberley / 100)

# 3. Sabiendo que la pista es de 100 metros calcula la velocidad media de cada uno de ellos en 
# metros por segundo. 
distancia = 100
velocidadHannah = distancia / segundosHannahTotal
velocidadJackie = distancia / segundosJackieTotal
velocidadKimberley = distancia / segundosKimberleyTotal
print("La velocidad media de Hannah Neise es de " + str(velocidadHannah) + " m/s.")
print("La velocidad media de Jackie Narracott es de " + str(velocidadJackie) + " m/s.")
print("La velocidad media de Kimberley Bos es de " + str(velocidadKimberley) + " m/s.")