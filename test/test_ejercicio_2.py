import pytest
from ejercicio_2 import crear_perfil

def test_perfil_sin_hobbies_ni_redes():
    esperado = "\n Nombre: Ana\nEdad: 25\n Hobbies: No especificados\nRedes Sociales: No especificadas\n"
    resultado = crear_perfil("Ana", 25)
    assert resultado == esperado


def test_perfil_con_hobbies():
    esperado = "\n Nombre: Juan\nEdad: 30\nHobbies:\n  - fútbol\n  - leer\nRedes Sociales: No especificadas\n"
    resultado = crear_perfil("Juan", 30, "fútbol", "leer")
    assert resultado == esperado


def test_perfil_con_redes_sociales():
    esperado = ("\n Nombre: Maria\nEdad: 22\n Hobbies: No especificados\n"
                "Redes Sociales:\n  - twitter: @maria123\n  - instagram: maria_insta\n")
    resultado = crear_perfil("Maria", 22, twitter="@maria123", instagram="maria_insta")
    assert resultado == esperado


def test_perfil_con_todo():
    esperado = ("\n Nombre: Luis\nEdad: 40\nHobbies:\n  - cocinar\n  - correr\n"
                "Redes Sociales:\n  - facebook: luis.fb\n  - linkedin: luis_ln\n")
    resultado = crear_perfil("Luis", 40, "cocinar", "correr", facebook="luis.fb", linkedin="luis_ln")
    assert resultado == esperado


def test_perfil_hobbies_vacios_en_argumento():
    # Pasar hobbies explícitamente vacío, debe mostrar no especificado
    esperado = "\n Nombre: Ana\nEdad: 25\n Hobbies: No especificados\nRedes Sociales: No especificadas\n"
    resultado = crear_perfil("Ana", 25, *[], **{})
    assert resultado == esperado
