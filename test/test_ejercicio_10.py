import pytest
from ejercicio_10 import explorar_estructura

# Prueba 1: Estructura simple (lista con números)
def test_explorar_estructura_simple(capsys):
    estructura = [1, 2, 3]
    explorar_estructura(estructura)
    captured = capsys.readouterr()
    expected_lines = [
        "Valor: 1, Profundidad: 2",
        "Valor: 2, Profundidad: 2",
        "Valor: 3, Profundidad: 2"
    ]
    assert captured.out.strip().split('\n') == expected_lines

def test_explorar_estructura_anidada(capsys):
    estructura = [1, [2, 3], {"a": 4, "b": [5, {"c": 6}]}]
    explorar_estructura(estructura)
    captured = capsys.readouterr()
    assert "Valor: 1, Profundidad: 2" in captured.out
    assert "Valor: 2, Profundidad: 3" in captured.out
    assert "Valor: 4, Profundidad: 3" in captured.out
    assert "Valor: 6, Profundidad: 5" in captured.out

# Prueba 3: Estructura vacía
def test_explorar_estructura_vacia(capsys):
    estructura = []
    explorar_estructura(estructura)
    captured = capsys.readouterr()
    assert captured.out.strip() == ""

def test_explorar_estructura_tipo_simple(capsys):
    elemento = 42
    explorar_estructura(elemento)
    captured = capsys.readouterr()
    assert captured.out.strip() == "Valor: 42, Profundidad: 1"
