"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""

from producto import Producto
from pedido import Pedido

agua = Producto("Agua", 1.5)
pan = Producto("Refresco", 2.0)

pedido_Juan = Pedido("Juan")

pedido_Juan.agregar_producto(agua)
pedido_Juan.agregar_producto(pan)

print(pedido_Juan.calcular_total())

print(pedido_Juan.mostrar_resumen())



