# DATOS CLIENTES: 

'''
Una compañía tiene dos bases de datos de clientes. La primera base de datos contiene 
el nombre del cliente, la dirección de correo electrónico y el número de teléfono. La 
segunda base de datos contiene el nombre del cliente, la dirección y el historial de 
pedidos. Escribe un programa que tome las dos bases de datos como listas de tuplas y 
devuelva una nueva lista de tuplas que contenga solo los clientes que aparecen en 
ambas bases de datos. Los clientes se consideran iguales si tienen el mismo nombre.
'''
resultado = []

base_datos1 = [("Juan", "juan@example.com", "555-1234"),
               ("Maria", "maria@example.com", "555-5678"),
               ("Pedro", "pedro@example.com", "555-9012")] 
base_datos2 = [("Juan", "Calle 123", ["Libro1", "Libro2"]),
               ("Maria", "Calle 456", ["Libro3"]), 
               ("Luis", "Calle 789", ["Libro4"])]

# Comprobara los nombres repetidos en hambas listas 
for cliente1 in base_datos1:
    nom1, email, telf = cliente1
    for cliente2 in base_datos2:
        nom2, dire, hist = cliente2
        if nom1 == nom2:# Si el nombre se repite...
            resultado.append((nom1, email, telf, dire, hist))# Agregar a una nueva lista los datos de los nombres que se repitam
print(resultado)            

