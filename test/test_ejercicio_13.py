import pytest
import os
from ejercicio_13 import agregar_producto, vender_producto, modificar_producto

@pytest.fixture(autouse=True)
def limpiar_archivo():
    # Limpiar antes de la prueba
    if os.path.exists("inventario.json"):
        os.remove("inventario.json")
    yield

    if os.path.exists("inventario.json"):
        os.remove("inventario.json")

def test_agregar_producto(capsys):
    inventario = []
    agregar_producto(inventario, "Camisa", 10, 50000)
    captured = capsys.readouterr()
    assert "Producto 'Camisa' agregado con ID 1" in captured.out
    assert len(inventario) == 1
    assert inventario[0]["id"] == 1

def test_vender_producto(capsys):
    inventario = [{"id": 1, "nombre": "Camisa", "cantidad": 10, "precio": 50000}]
    vender_producto(inventario, 1, 3)
    captured = capsys.readouterr()
    assert "Venta realizada: 3 unidades de 'Camisa'" in captured.out
    assert inventario[0]["cantidad"] == 7


def test_modificar_producto(capsys):
    inventario = [{"id": 1, "nombre": "Camisa", "cantidad": 10, "precio": 50000}]
    modificar_producto(inventario, 1, nuevo_nombre="Pantalón", nueva_cantidad=20)
    captured = capsys.readouterr()
    assert "Producto con ID 1 modificado correctamente." in captured.out
    assert inventario[0]["nombre"] == "Pantalón"
    assert inventario[0]["cantidad"] == 20

