def contar_apariciones(filename, palabra):
    ''' contar aparciones de una 
    palabra en texto '''

    with open(filename, "r") as file: # abrir texto
        texto = file.read() # guardar contenido en una variable 
        count = texto.count(palabra) # contar el numeros de apariciones 

        return count
    
# Ejemplo de uso 
filename = "texto.txt"
palabra_contar = "Patinaje"    

ocurrencias = contar_apariciones(filename, palabra_contar)
print(f"La palabra {palabra_contar} aparece {ocurrencias} veces en el texto")