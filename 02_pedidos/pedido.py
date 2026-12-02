"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""
from producto import Producto

class Pedido:
    def __init__(self, cliente):
        self.cliente = cliente
        self._productos = []

    def agregar_producto(self, producto):
        if isinstance(producto, Producto):
            self._productos.append(producto)
        else:
            raise ValueError("Objeto no valido")

    def calcular_total(self):
        total = sum(producto.precio for producto in self._productos)
        return total

    def mostrar_resumen(self):
        return f"Cliente: {self.cliente}, Total: {self.calcular_total()}, Productos: {[producto.mostrar_info() for producto in self._productos]}"


    