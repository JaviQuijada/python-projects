# LA BIBLIOTECA: 

'''
Una biblioteca tiene una lista de libros y sus autores. Crea un programa que tome la lista 
de libros y sus autores como una lista de tuplas, donde cada tupla contiene el título del 
libro y el nombre del autor, y devuelva una nueva lista de tuplas que contenga el título del 
libro y el apellido del autor.
'''

# Lista de libros
lista_libros = [("El aleph", "Jorge Luis Borges"),
                ("Cien años de soledad", "Garbriel Garcia Márquez"),
                ("La ciudad y los perros", "Mario Vargas Llosa")]

# hacer una lista con titulos de los libros otra de los nombres y otra con los apellidos 
titulos_nombres = []
titulos_apellidos = []
for titulo, autor in lista_libros:
    partes = autor.split() # Dividir el segundo elemento por espacios
    nombres = partes[0] # Deducimos que la primera parte de la division por espacios son los nombres
    apellidos = partes[-1] # Con esto solo seleccionamos el último apellido

    titulos_nombres.append((titulo, nombres)) # Añadimos cada titulo y nombre a su lista 
    titulos_apellidos.append((titulo, apellidos)) # Añadimos cada titulo y apellido a su lista 

# Covertir las listas con la informacion agregada a tuplas
titulos_nombres = tuple(titulos_nombres)
titulos_apellidos = tuple(titulos_apellidos)

# Imprimir por pantalla resultado
print("\n La tupla de libros y su nombre es: ")
print(titulos_nombres)
print("\n La tupla de libros y su apellido es: ")
print(titulos_apellidos)
