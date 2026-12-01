"""Pega aquí TU implementación del prelaboratorio y amplíala durante el laboratorio.

No hay solución base ni métodos por completar: recupera tu archivo propio.
"""

class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self._disponible = True

    def prestar(self):
        if self._disponible:
            self._disponible = False

    def devolver(self):
        self._disponible = True

    def mostrar_info(self):
        return self.titulo, self.autor, "Disponible" if self._disponible else "Prestado"

class Biblioteca:
    def __init__(self):
        self._libros = []

    def agregar_libro(self, libro):
        if libro not in self._libros:
            self._libros.append(libro)

    def buscar_por_titulo(self, titulo):

        for librito in self._libros:
            if librito.titulo == titulo:
                return librito.mostrar_info()
        return None
    def listar_disponibles(self):
        disponibles = []
        for libro in self._libros:
            if libro._disponible:
                disponibles.append(libro.titulo)
        return disponibles
    def prestar_por_titulo(self, titulo):
        for libro in self._libros:
            if libro.titulo == titulo and libro._disponible:
                libro.prestar()
                return True
        return False

MundoManga = Biblioteca()

Jujustu_kaisen = Libro("Jujutsu Kaisen", "Gege Akutami", "2021")
Mob_psycho = Libro("Mob Psycho", "One", "2012")
Bocchi_the_Rock = Libro("Bocchi the Rock", "Aki Hamazi", "2017")

MundoManga.agregar_libro(Jujustu_kaisen)
MundoManga.agregar_libro(Mob_psycho)
MundoManga.agregar_libro(Bocchi_the_Rock)

print(MundoManga.buscar_por_titulo("Mob Psycho"))

Mob_psycho.prestar()
print(Mob_psycho.mostrar_info())

Mob_psycho.prestar()

Mob_psycho.devolver()
Mob_psycho.mostrar_info()

print(MundoManga.buscar_por_titulo("Carlitos y la busqueda del 01"))




