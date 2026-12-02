"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""


from producto import Producto
from pedido import Pedido

def test_total():
    agua = Producto("Agua", 1.5)
    pan = Producto("Refresco", 2.0)
    pedido = Pedido("Juan")
    pedido.agregar_producto(agua)
    pedido.agregar_producto(pan)
    assert pedido.calcular_total() == 3.5

def test_pedido_vacio():
    pedido = Pedido("Juan")
    assert pedido.calcular_total() == 0

def test_tipo_incorrecto():
    pedido = Pedido("Juan")
    try:
        pedido.agregar_producto(8)
    except ValueError as error:
        assert str(error) == "Objeto no valido"
