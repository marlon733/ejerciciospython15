import pytest
from ejercicio_6 import aplicar_descuento
def test_aplicar_descuento():
    productos = [
        {"nombre": "Camisa", "precio": 50000},
        {"nombre": "Pantalón", "precio": 80000}
    ]
    resultado = aplicar_descuento(productos)
    esperado = [45000.0, 72000.0]  # 10% descuento
    assert resultado == esperado

def test_aplicar_descuento_lista_vacia():
    resultado = aplicar_descuento([])
    assert resultado == []

def test_aplicar_descuento_precio_cero():
    productos = [{"nombre": "Gratis", "precio": 0}]
    resultado = aplicar_descuento(productos)
    assert resultado == [0.0]

def test_aplicar_descuento_precio_decimal():
    productos = [{"nombre": "Producto", "precio": 123.45}]
    resultado = aplicar_descuento(productos)
    esperado = [111.105]  # 123.45 * 0.9
    assert resultado == esperado