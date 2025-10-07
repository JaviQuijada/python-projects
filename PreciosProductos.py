'''Analisis de precios productos.
Escribir un programa de Python que analice una lista de precios de productos ,
el cual indique el precio mas bajo , el precio mas alto y tambien haga 
un promedio de todos los precios de la lista '''

# Crear lista de precios y mostrar por pantalla
preciosProductos = [13.60, 12.40, 10.99, 11.20, 20.10]
preciosOrdenados = sorted(preciosProductos)
print("los precios son: ", preciosProductos)

# Muestra el precio mas bajo
print("El precio mas bajo es: ", preciosOrdenados[0])

# Miuestre el precio mas alto

print("El precio mas alto es: ", preciosOrdenados[-1])

# Calcula el promedio de todos los precios y muestralo por pantalla 
precioTotal = 0
for precio in preciosProductos:
   precioTotal += precio # Sumamos todos los precios
precioPromedio = precioTotal / len(preciosProductos) # Sacamos la media utilazando la longitud de la lista 

print("El promedio de todos los precios es: ", precioPromedio)


