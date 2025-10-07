# Declaramos funcion principal.
def buscar_cantidiad_producto(inventario, codigo_producto, inicio = 0,fin = None):
    if fin is None:
        fin = len(inventario) - 1
    # Caso base : si el rango no es valido
    if inicio > fin:
        return 0

    medio = (inicio + fin) // 2  

    # Comparar el codigo del producto con el codigo de la posicion media
    if inventario[medio]["codigo"] == codigo_producto:
        #caso base PRIMERO
        return inventario[medio]["cantidad"]
    elif inventario[medio]["codigo"] < codigo_producto:
        # El codigo estara en el lado derecho del inventario
        return buscar_cantidiad_producto(inventario, codigo_producto, medio + 1,fin)
    else:
        # El codigo va a estar en el lado izquierdo del inventario
        return buscar_cantidiad_producto(inventario, codigo_producto, inicio,medio - 1)

# Declarar inventario
inventario = [
    {"codigo": 101, "cantidad": 50},
    {"codigo": 204, "cantidad": 30},
    {"codigo": 307, "cantidad": 80},
    {"codigo": 412, "cantidad": 20},
    {"codigo": 515, "cantidad": 40}
]

codigo_producto = 307
cantidad_disponible = buscar_cantidiad_producto(inventario, codigo_producto)
print(f"Cantidad de insumos disponibles para el producto {codigo_producto} es de: {cantidad_disponible}")