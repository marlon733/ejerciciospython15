import pytest
import os
from ejercicio_15 import agregar_libro, prestar_libro, buscar_libro
@pytest.fixture(autouse=True)
def limpiar_archivo():
    # Limpiar antes de la prueba
    if os.path.exists("biblioteca.json"):
        os.remove("biblioteca.json")
    yield
    # Limpiar después de la prueba
    if os.path.exists("biblioteca.json"):
        os.remove("biblioteca.json")

def test_agregar_libro(monkeypatch, capsys):
    libros = []
    inputs = iter(["Cien Años de Soledad"])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    agregar_libro(libros)
    captured = capsys.readouterr()
    assert "Libro 'Cien Años de Soledad' agregado con ID 001." in captured.out
    assert len(libros) == 1
    assert libros[0]["libro_id"] == "001"

def test_prestar_libro():
    libros = [{"libro_id": "001", "titulo": "Cien Años de Soledad", "prestado_a": None}]
    exito = prestar_libro("001", "Juan", libros)
    assert exito == True
    assert libros[0]["prestado_a"] == "Juan"

def test_prestar_libro_ya_prestado():
    libros = [{"libro_id": "001", "titulo": "Cien Años de Soledad", "prestado_a": "Ana"}]
    exito = prestar_libro("001", "Juan", libros)
    assert exito == False

def test_buscar_libro():
    libros = [
        {"libro_id": "001", "titulo": "Cien Años de Soledad", "prestado_a": None},
        {"libro_id": "002", "titulo": "El Quijote", "prestado_a": None}
    ]
    resultados = buscar_libro("cien", libros)
    assert len(resultados) == 1
    assert resultados[0]["titulo"] == "Cien Años de Soledad"

def test_buscar_libro_sin_resultados():
    libros = [{"libro_id": "001", "titulo": "Cien Años de Soledad", "prestado_a": None}]
    resultados = buscar_libro("harry", libros)
    assert resultados == []

