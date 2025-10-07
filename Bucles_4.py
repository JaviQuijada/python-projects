# Bucles 4

'''4. Crea un programa en el que se pregunte al usuario por una frase y una letra, y muestre por 
pantalla el número de veces que aparece la letra en la frase.'''

# Prgunta al usuario por una frase
frase = input("Introduce una frase. ")


# Pregunta al usuario opor una letra de la frase
letra = input("Introduce una letra. ")

# Recorre con un bucle la frase para contabilizar
# cuantas vevces aparece la letra 
contador = 0
for apariciones in frase:
    if apariciones == letra:
        contador += 1

# imprime en pantalla cuantas veces se repite la letra
print("La letra introducida se repite", contador, "veces")