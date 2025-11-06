import pytest
from ejercicio_8 import procesar_texto

def test_procesar_texto_con_palabras_mayusculas_minusculas():
    texto = "PYTHON java JAVASCRIPT"
    palabras, longitudes = procesar_texto(texto)
    esperado_palabras = ["PYTHON", "JAVASCRIPT"]  # "java" tiene 4 letras, no pasa
    esperado_longitudes = {"PYTHON": 6, "JAVASCRIPT": 10}
    assert palabras == esperado_palabras
    assert longitudes == esperado_longitudes

def test_procesar_texto_con_espacios_extra():
    texto = "  Hola   mundo   programacion  "
    palabras, longitudes = procesar_texto(texto)
    esperado_palabras = ["PROGRAMACION"]
    esperado_longitudes = {"PROGRAMACION": 12}
    assert palabras == esperado_palabras
    assert longitudes == esperado_longitudes

