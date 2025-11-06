import pytest
from ejercicio_3 import crear_contador  


def test_contadores_independientes():
    contador_a = crear_contador()
    contador_b = crear_contador()

    # El contador A debería empezar en 1, luego 2, luego 3
    assert contador_a() == 1
    assert contador_a() == 2
    assert contador_a() == 3

    # El contador B es independiente y debería empezar en 1, luego 2
    assert contador_b() == 1
    assert contador_b() == 2

    # El contador A al llamarlo debe continuar en 4
    assert contador_a() == 4


def test_incrementos_solitarios():
    contador = crear_contador()
    assert contador() == 1
    assert contador() == 2
    assert contador() == 3
