# Recursividad
'''
Ejercicio relacionado con las torres de hanoi.Tenemos 3 torres
Usando la recursividad mueve los discos de la torre "a" (origen)
 a la torre "b" (destino) usando para ello la torre "c" (auxiliar)'''

# Crear funcion para imprimir movimientos .
def mover_disco(desde,hacia,disco):
    print(f"Mover disco {disco} de la torre {desde} hacia la torre {hacia}")

# Crear funcion para mover discos .
def torre_de_hanoi(n,origen,destino,auxiliar):
    if n == 1:
        mover_disco(origen,destino,n)
        return
   
    # continuar con la recursividad
    torre_de_hanoi(n-1,origen,auxiliar,destino)
    mover_disco(origen,destino,n)
    torre_de_hanoi(n-1,auxiliar,destino,origen)

# Llamar a la funciom
torre_de_hanoi(3,"Origen","Destino","Auxiliar")

    