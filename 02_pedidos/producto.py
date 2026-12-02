"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""
class Producto:
    def __init__(self, nombre: str, precio: float):
        self.nombre = nombre
        assert precio > 0, "El precio no puede ser negativo"
        self.precio = precio

    def mostrar_info(self):
        return f"Producto: {self.nombre}, Precio: {self.precio}"