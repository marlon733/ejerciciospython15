import pytest
import os
from ejercicio_11 import agregar_tarea, ver_tareas  # Cambia 'tu_modulo' al nombre de tu archivo


@pytest.fixture(autouse=True)
def limpiar_archivo():
    if os.path.exists("tareas.txt"):
        os.remove("tareas.txt")
    yield

    if os.path.exists("tareas.txt"):
        os.remove("tareas.txt")


def test_agregar_tarea(capsys):
    agregar_tarea("Comprar leche")
    captured = capsys.readouterr()
    assert "Tarea agregada." in captured.out
    # Verificar que se escribió en el archivo
    with open("tareas.txt", "r", encoding="utf-8") as f:
        contenido = f.read()
        assert "Comprar leche\n" == contenido


def test_ver_tareas():
    # Agregar algunas tareas primero
    agregar_tarea("Tarea 1")
    agregar_tarea("Tarea 2")
    tareas = ver_tareas()
    assert tareas == ["Tarea 1", "Tarea 2"]

def test_ver_tareas_archivo_no_existe():
    tareas = ver_tareas()
    assert tareas == []

