

class Restaurante:
    def __init__(self, nombre):
        self.nombre = nombre

    def realizar_pedidos(self, tipo_pedido, detalles):
        if tipo_pedido == "para_llevar":
            # Logica para manejar pedidos para llevar
            print(f"Procesando pedido para llevar: {detalles}")
        elif tipo_pedido == "comer_en_local": 
            # Logica para manejar pedidos para comer en el local 
            print(f"Procesando pedido para comer en el local: {detalles}")
        elif tipo_pedido == "entrega_a_domicilio":
            # Logica para manejar pedidos entrega a domicilio
            print(f"Procesando pedido de entrega a domicilio: {detalles}")
        else:
            print("Pedido no valido")              
        