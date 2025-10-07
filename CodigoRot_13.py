# Codigo Rot 13

'''1. Desarrolla un script que recibiendo de entrada una cadena de caracteres devuelva el texto 
codificado según el cifrado ROT13 '''

# Desarrollar alfabeto donde trabajar con mensaje
alfabeto = "abcdefghijklmnopqrstuvwxyz"
# Desarrollar el alfabeto tambien en mayusculas
alfabeto_mayusculas = alfabeto.upper()

# Introducior mensaje a encriptar
mensaje = input("Escribe el mensaje a cifrar: ")
# Crear una varianle para almacenar mensaje cifrado
mensaje_cifrado = ""
# 2ª Parte del ejercicio...
# Introducimos una variable con el mensaje de comparacion
# para saber si los dos mensajes coinciden entre ellos
mensaje_comparacion = input("Escribe el mensaje cifrado: ")

# Bucle para recorrer cada letra del caracter
# primero con la mayusculas 
for letra in mensaje:
    if letra in alfabeto:
        for i in range(len(alfabeto)):
            if letra == alfabeto[i]:
                letra_indice = i
                # En el caso de que la letra se encuentre fuera
                # del rango posible para calcular (>13)
                if letra_indice + 13 >= 26:
                    # restar 26 para volver al principio
                    # una vez sumado los 13
                    letra_indice = letra_indice - 26

                # Calculmos el nuevo indice .
                nueva_letra = letra_indice + 13
                # Adjudicar letra cifrada 
                letra_cifrada = alfabeto[nueva_letra]

        # Añadir cada una de las letras cifradas en el bucle 
        # del rango.
        mensaje_cifrado = mensaje_cifrado + letra_cifrada
    # Hacer exactamente lo mismo pero con las letras en mayusculas   
    elif letra in alfabeto_mayusculas:
        for i in range(len(alfabeto_mayusculas)):
            if letra == alfabeto_mayusculas[i]:
                letra_indice = i
                # En el caso de que la letra se encuentre fuera
                # del rango posible para calcular (>13)
                if letra_indice + 13 >= 26:
                    # restar 26 para volver al principio
                    # una vez sumado los 13
                    letra_indice = letra_indice - 26

                # Calculmos el nuevo indice .
                nueva_letra = letra_indice + 13
                # Adjudicar letra cifrada 
                letra_cifrada = alfabeto_mayusculas[nueva_letra]

        # Añadir cada una de las letras cifradas en el bucle 
        # del rango.
        mensaje_cifrado = mensaje_cifrado + letra_cifrada 
    # Si la letra introducida no aparece en la lista de alfabetos
    # Incluirla sin hacer modificaciones
    else:
        mensaje_cifrado = mensaje_cifrado + letra
# Imprime por pantalla el mensaje cifrado
print(f"El mensaje cifrado es: {mensaje_cifrado}")       
             
'''2. Desarrolla ahora un script que compare dos cadenas de caracteres y nos diga si una de ellas 
esta codificación ROT13 de la otra.  '''
 # Hacer comparativa de los mensajes para saber si corresponden entre ellos 
if mensaje_cifrado == mensaje_comparacion:
    print("El mensaje cifrado es correcto") 
else:
    print("Los mensajes no corresponden, el mensaje cifrado no es correcto")    


