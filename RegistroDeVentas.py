#REGISTRO DE VENTAS:
''' 
Tienes una tienda y deseas realizar un seguimiento de las ventas diarias 
de tus productos. Cada producto tiene un nombre y una cantidad 
para almacenar la información de las ventas. El programa debe permitir 
registrar las ventas de productos, actualizar la cantidad vendida de un 
producto existente y calcular el total de ventas diarias.'''

# Crear un diccionario vacio de ventas diarias.
ventas_diarias = {}

while True:
    continuar = True

  
     # Crear una instrucion donde el usuario agregue el producto y prescio del articulo vendido
    while continuar:
        articulo = input("Intruduce el articulo vendido: ")
        precio = float(input("Introduce el precio del articulo: "))
        # Añade los datos introduccidos por el usuario
        ventas_diarias[articulo] = precio

        #Pregunta al usuario si quiere siguir 
        continuar = input("\n¿Quiéres introducir un nuevo producto? (si/no): ").lower()
        if continuar != "si":
            continuar = False
        
    # Imprimir por pantalla resultado de forma dinamica
    print("\nLas ventas registradas son: ")
    for articulo, precio in ventas_diarias.items():
        print("\n Articulo: ", articulo, "\n Precio: ", precio)

    # Hacer que el programa de la oportunidad de actualizar una nueva venta 
    mas_ventas = input("¿Quieres registrar una nueva venta? (si/no)").lower()
    if mas_ventas == "si": 
        continue 
        
# Cuando ya no haya mas venta deje de añadir productos     
    else:
     print("No hay mas ventas por hoy")
     print("-------------------------")
# Una vez terminado de registra las ventas hacer que devuelva por pantalla
# la cantidad de articulos vendido y precio total de todos ellos 
    cantidad_total = len(ventas_diarias)
    precio_total = sum(ventas_diarias.values())
    print("\n El Resultado final de las ventas de hoy 26/05/2025 ha sido")
    print("---------------------------------------------------------------")
    print("EL total de productos vendidos han sido ", cantidad_total, "unidades")
    print(f"La cantidad de dinero ingresaso ha sido {precio_total:.2f} euros")  
    break
    


 
