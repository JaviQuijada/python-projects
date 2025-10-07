#REGISTRO DE PUNTAJES: 
'''
Implementa un programa en Python que permita registrar y mantener un 
seguimiento de los puntajes de un juego. El programa debe permitir a los 
jugadores ingresar sus nombres y puntajes, almacenarlos en un 
diccionario y proporcionar funcionalidades para mostrar el puntaje más 
alto, el promedio de puntajes y la cantidad total de jugadores.
'''

# Crear un diccionario vacio 
puntajes = {}

# Pedir al usuario que introduzca los nombres y puntuaciones de los jugadores
nuevo_jugador = True
while nuevo_jugador:
    nombre = input("Introduce el nombre del jugador: ")
    puntuacion = float(input("Introduce la puntuacion del jugador: "))
    # Agregar jugadores y puntacion a diccionario
    puntajes[nombre] = puntuacion

    respuesta = input("¿Quieres agregar un nuevo jugador? (si/no) ").lower()
    if respuesta == "si":
        nuevo_jugador = True
    else:
        nuevo_jugador = False
        #Ya tenemos el diccionario de jugadores y puntuaciones creado

# Mostrar el puntuaje mas alto
mayor_puntuacion = max(puntajes.values())
print("\n La puntacion mas alta ha sido:")
print(mayor_puntuacion)

# Mostrar el promedio de puntajes
suma_puntajes = sum(puntajes.values()) # Sumamos todos los puntajes introducidos
cantidad_puntajes = len(puntajes) # Calculamos la cantidad de jugadores/puntajes agregados
promedio_puntajes = suma_puntajes / cantidad_puntajes # Hacemos la media
print("\n El promedio de puntajes es:") 
print(f"{promedio_puntajes:.2f}")

# Mostrar la cantidad de jugadores que participarón
print("\n Han participado", cantidad_puntajes, "jugadores")

# Para finalizar imprimos en pantalla el resultado del jugador ganado con su puntaje
jugador_max = max(puntajes, key=puntajes.get)
puntaje_max = puntajes[jugador_max]

print("\n Jugador con el puntaje más alto:", jugador_max)
print("Con un puntaje de", puntaje_max, "puntos.")



