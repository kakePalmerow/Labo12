"""Escribe aquí al menos 3 pruebas pytest de tu propia biblioteca.

Sugerencias: buscar título existente, rechazo de segundo préstamo,
lista de libros disponibles tras prestar uno.
"""
from biblioteca import MundoManga, Jujustu_kaisen, Mob_psycho, Bocchi_the_Rock

MundoManga.agregar_libro(Jujustu_kaisen)
MundoManga.agregar_libro(Mob_psycho)
MundoManga.agregar_libro(Bocchi_the_Rock)

print(MundoManga.listar_disponibles())
print(MundoManga.prestar_por_titulo("Bocchi the Rock"))
print(MundoManga.prestar_por_titulo("Bocchi the Rock"))