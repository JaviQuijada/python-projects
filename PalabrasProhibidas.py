# Palabras prohibidas

'''Define una lista de 5 palabras aleatorias y una lista de letras prohibidas que contenga tres letras. 
Filtra las palabras en tu lista original crea una nueva lista de palabras filtradas que solo contenga 
aquellas palabras que no tienen ninguna letra prohibida.  '''

# Hacer una lista de palabras aleatorias.
palabra_aleatoria = ["ordenador","perro","mesa","hamburguesa","patines"]

# Hacer una lista de letras prohibidas
letras_prohibidas = ["u","o","l"]

# Crear lista de palabras filtradas "vacia"
palabras_filtradas = []

# Hacer un bucle para pasar por toda las palabras de la lista.
for palabra in palabra_aleatoria:
    incluir = True
    # Dentro de ese bucle hacer otro con una condicional donde compruebe
# si la letra esta incluida en la palabra.
    for letras in letras_prohibidas:
        if letras in palabra:
            incluir = False

# Hacer una lista para palabras sin letra prohibida 
    if incluir == True:    
     palabras_filtradas.append(palabra) 

# Imprimir por pantalla lista de palabras que no contienen las letras prohibidas 
print("Estas son las palabras que no contienen las letras prohibidas: ", palabras_filtradas)


