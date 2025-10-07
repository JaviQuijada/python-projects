 #SISTEMA DE GESTION DE BIBLIOTECA
''' 
Crea un sistema de gestión de una biblioteca utilizando clases en Python. 
Debes implementar las siguientes clases:
 1. “Libro”: Representa un libro con atributos como título, autor y número de 
ejemplares disponibles.
 2. “Usuario”: Representa a un usuario de la biblioteca con atributos como 
nombre, número de identificación y lista de libros prestados.
 3. “Biblioteca”: Representa la biblioteca en sí, con métodos para agregar 
libros, prestar libros a usuarios, devolver libros y mostrar el inventario.
'''
# Crear una clase Libro
    # con atributos ( titulo, autor y número de ejemplares disponibles)
class Libro:
    def __init__(self, titulo, autor, num_ejemplares):
        self.titulo = titulo
        self.autor = autor
        self.num_ejemplares = num_ejemplares         

# Creau una clas Usuario
    # con atributos (nombre, número de indentificacion y lista de libros prestados)
class Usuario:
    def __init__(self,nombre, num_id):
        self.nombre = nombre
        self.num_id = num_id
        self.libros_prestados = []

#Crear una classe Biblioteca
    # con metodos (agregar libro, devolver libro y mostrar inventario)
class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar(self, libro):
        self.libros.append(libro)

    def prestar(self, usuario, titulo):
        for libro in self.libros:
            if libro.titulo == titulo and libro.num_ejemplares > 0:
                usuario.libros_prestados.append(libro)
                libro.num_ejemplares -= 1
                print(f"El libro {titulo} ha sido prestado a {usuario.nombre}")
                return
        print("Ejemplar no disponible")

    def devolver(self, usuario, titulo):
        for libro in usuario.libros_prestados:
            if libro.titulo == titulo:
                usuario.libros_prestados.remove(libro)
                libro.num_ejemplares += 1
                print(f"El libro {titulo} ha sido devuelto por {usuario.nombre}")

    def mostrar(self):
        for libro in self.libros:
            print(f"{libro.titulo} de {libro.autor} - Diponibles: {libro.num_ejemplares}")          



# Ejemplo de uso
biblioteca = Biblioteca()
libro1 = Libro("Obra poetica", "Ricardo Molina", 5)
libro2 = Libro("Narraciones extraordinarias", "Edgar Allan Poe", 4)
biblioteca.agregar(libro1)
biblioteca.agregar(libro2)

usuario1 = Usuario("Javi", 2504)
usuario2 = Usuario("Lorena", 2912)

biblioteca.prestar(usuario1, "Obra poetica")
biblioteca.prestar(usuario2, "Narraciones extraordinarias")

biblioteca.devolver(usuario1,  "Obra poetica")

biblioteca.mostrar()
               
