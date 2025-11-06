import pytest
import os
from ejercicio_14 import generar_reporte, agregar_estudiante_interactivo, \
    agregar_cursos_interactivo



@pytest.fixture(autouse=True)
def limpiar_archivos():
    # Limpiar antes de la prueba
    for archivo in ["estudiantes.csv", "cursos.json", "reporte.txt"]:
        if os.path.exists(archivo):
            os.remove(archivo)
    yield
    # Limpiar después de la prueba
    for archivo in ["estudiantes.csv", "cursos.json", "reporte.txt"]:
        if os.path.exists(archivo):
            os.remove(archivo)

def test_generar_reporte():
    estudiantes = [{"C1": "Ana", "C2": 20, "C3": 8.5}, {"C1": "Juan", "C2": 22, "C3": 9.0}]
    cursos = {"Ana": ["Matemáticas", "Historia"], "Juan": []}
    reporte = generar_reporte(estudiantes, cursos)
    expected = ("Estudiante: Ana\nCursos: Matemáticas, Historia\n\n"
                "Estudiante: Juan\nCursos: No hay registros de cursos.\n")
    assert reporte == expected


def test_agregar_estudiante_interactivo(monkeypatch, capsys):
    estudiantes = []
    inputs = iter(["Ana", "20", "8.5", "n"])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    agregar_estudiante_interactivo(estudiantes)
    captured = capsys.readouterr()
    assert "Estudiante agregado correctamente." in captured.out
    assert len(estudiantes) == 1
    assert estudiantes[0]["C1"] == "Ana"


def test_agregar_cursos_interactivo(monkeypatch, capsys):
    cursos = {}
    inputs = iter(["Ana", "Matemáticas, Historia", "n"])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    agregar_cursos_interactivo(cursos)
    captured = capsys.readouterr()
    assert "Cursos actualizados para Ana." in captured.out
    assert cursos["Ana"] == ["Matemáticas", "Historia"]


