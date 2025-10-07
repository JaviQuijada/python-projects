# Bucles 3

'''3. Crea un script que pida al usuario una palabra y luego muestre por pantalla una a una las letras 
de la palabra introducida empezando por la última. '''

# Pedir a ususario una palabra 
palabra = input("Introduce una palabra: ")

# Ivertir la  palabra 
palabraInvertida = palabra[::-1]

# Imprimir por pantalla palabra alreves 
print(palabraInvertida)

# Imprime una a una las letras de la palabra invertida
#longitud = len(palabraInvertida)

for letra in range(len(palabraInvertida)):
   print(palabraInvertida[letra])
