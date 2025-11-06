import pytest
from ejercicio_9 import procesar_numeros, procesar_texto


def test_procesar_numeros_suma_correcta():
    entrada = "1, 2, 3, 4"
    resultado = procesar_numeros(entrada)
    assert resultado == 10


def test_procesar_numeros_entrada_invalida(capsys):
    entrada = "1, dos, 3"
    resultado = procesar_numeros(entrada)
    assert resultado is None  # La función no retorna nada en caso de error
    captured = capsys.readouterr()
    assert "Error: asegúrate de ingresar solo números separados por comas." in captured.out

