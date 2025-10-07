

from abc import ABC, abstractmethod

class ManejarPedidos(ABC):
    @abstractmethod
    def realizar_pedido(self,detalles):
        pass


class PedidoParaLlevar(ManejarPedidos):
    def realizar_pedido(self,detalles):
        print(f"Procesando pedido para llevar: {detalles}")


class PedidoLocal(ManejarPedidos):
    def realizar_pedido(self,detalles):
        print(f"Procesando pedido para comer en el local: {detalles}")


class PedidoEntregaDomicilio(ManejarPedidos):
    def realizar_pedido(self,detalles):
        print(f"Procesando pedido para entregar a domicilio: {detalles}")     

class PedidoEspacial(ManejarPedidos):
    def realizar_pedido(self, detalles):
        print(f"Procesando pedido para evento especial: {detalles}")

class Restaurante:
    def __init__(self,nombre) -> None:
        self.nombre = nombre
        self.manejador_pedidos = []

    def registrar_pedidos(self,pedido):
        self.manejador_pedidos.append(pedido)

    def realizar_pedido(self, pedido: ManejarPedidos, detalles: str):
        pedido.realizar_pedido(detalles)  


restaurante = Restaurante("Mi restaurante de pastas.") 
restaurante.registrar_pedidos(PedidoParaLlevar())
restaurante.registrar_pedidos(PedidoLocal())
restaurante.registrar_pedidos(PedidoEntregaDomicilio())
restaurante.registrar_pedidos(PedidoEspacial())
restaurante.realizar_pedido(PedidoParaLlevar(), "Plato de pasta grande")
restaurante.realizar_pedido(PedidoEspacial(), "Plato especial de marisco")