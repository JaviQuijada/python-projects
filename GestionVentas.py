# GESTIÓN DE VENTAS
''' 
Crea un programa que permita gestionar las ventas de una tienda. Utiliza una 
estructura de datos adecuada para almacenar la información de las ventas 
(por ejemplo, una lista de diccionarios). Implementa dos funciones, una para 
agregar el producto vendido con su precio y otro para mostrar las ventas de 
productos con sus respectivos precios.
'''
# Crear una lista vacia
gestion_ventas = []

# Fucion para agregar una venta
def agregar_venta(producto, precio):
    venta = {"Producto": producto, "Precio": precio}
    gestion_ventas.append(venta)
    print(f"Venta agregada: {producto} - {precio} Euros")

# Funcion para mostrar todas las ventas 
def mostrar_ventas():
    if not gestion_ventas:
        print("\n No hay ventas registrada")
    else:
        print("\n Ventas registradas")    
        for venta in gestion_ventas:
            print(f"- {venta["Producto"]}: {venta["Precio"]} Euros")    

# Agregar ventas con funcion 
agregar_venta("Patines", 250)
agregar_venta("Ruedas", 30)
agregar_venta("Cierres", 15)

# Mostrar las ventas
mostrar_ventas()