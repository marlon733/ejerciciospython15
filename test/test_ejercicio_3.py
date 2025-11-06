import pytest
from ejercicio_3 import crear_contador


def test_contadores_independientes():
    contador_a = crear_contador()
    contador_b = crear_contador()

    assert contador_a() == 1
    assert contador_a() == 2
    assert contador_a() == 3

    assert contador_b() == 1
    assert contador_b() == 2

    assert contador_a() == 4


def test_incrementos_solitarios():
    contador = crear_contador()
    assert contador() == 1
    assert contador() == 2
    assert contador() == 3
