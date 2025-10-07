# TIENDA ONLINE 
'''
Crea una clase "Producto" con atributos como nombre, precio y cantidad en 
stock. Luego, crea una clase "Tienda" que contenga una lista de productos 
disponibles y métodos para agregar productos, mostrar el inventario y 
realizar una compra.
'''

class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def __str__(self):
        return f"{self.nombre} - {self.precio}€ - Stock: {self.stock}"
    
class Tienda:

    def __init__(self):
       self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)        

    def mostrar_inventario(self):
        if not self.productos:
            print("No hay productos en la tienda.")
        else:
            for producto in self.productos:
                print(producto)
    
    def comprar_productos(self, nombre_producto, cantidad):
        for producto in self.productos:
            if producto.nombre == nombre_producto:
                if producto.stock >= cantidad:
                    producto.stock -= cantidad
                    print(f"Compra exitosa: {cantidad} x {producto.nombre}")
                    if producto.stock == 0:
                        self.productos.remove(producto)
                        print(f"'{producto.nombre}' eliminado del inventario (stock agotado).")
                    return    
                    
                else:
                    print(f"Producto '{producto.nombre}' esta agotado.")
                    return
        print("Producto agotado.")        

# Crear productos
p1 = Producto("Camisa", 20.0, 5)
p2 = Producto("Pantalón", 35.0, 2)

# Crear tienda
mi_tienda = Tienda()

# Agregar productos
mi_tienda.agregar_producto(p1)
mi_tienda.agregar_producto(p2)

# Mostrar inventario inicial
mi_tienda.mostrar_inventario()

# Comprar varias unidades
mi_tienda.comprar_productos("Camisa", 3)
mi_tienda.comprar_productos("Pantalón", 2)

# Inventario tras compras
mi_tienda.mostrar_inventario()
