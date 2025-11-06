import pytest
import os
from ejercicio_12 import analizar_csv, agregar_estudiante, mostrar_columnas  # Cambia 'tu_modulo' al nombre de tu archivo

# Fixture para limpiar el archivo antes y después de cada prueba
@pytest.fixture(autouse=True)
def limpiar_archivo():
    # Limpiar antes de la prueba
    if os.path.exists("estudiantes.csv"):
        os.remove("estudiantes.csv")
    yield
    # Limpiar después de la prueba
    if os.path.exists("estudiantes.csv"):
        os.remove("estudiantes.csv")

def test_analizar_csv():
    # Crear archivo con datos
    agregar_estudiante("estudiantes.csv", "ANA", 20, 8.5)
    agregar_estudiante("estudiantes.csv", "JUAN", 22, 9.0)
    resultados = analizar_csv("estudiantes.csv", "C3")
    assert resultados['promedio'] == 8.75
    assert resultados['maximo'] == 9.0
    assert resultados['minimo'] == 8.5


def test_analizar_csv_error_sin_valores():
    agregar_estudiante("estudiantes.csv", "ANA", 20, 8.5)
    with pytest.raises(ValueError, match="No se encontraron valores numéricos"):
        analizar_csv("estudiantes.csv", "C1")  # C1 es texto

def test_agregar_estudiante():
    agregar_estudiante("estudiantes.csv", "ANA", 20, 8.5)
    with open("estudiantes.csv", "r", encoding="utf-8") as f:
        contenido = f.read()
        assert "C1,C2,C3" in contenido
        assert "ANA,20,8.5" in contenido
def test_mostrar_columnas():
    agregar_estudiante("estudiantes.csv", "ANA", 20, 8.5)
    columnas = mostrar_columnas("estudiantes.csv")
    assert columnas == ["C1", "C2", "C3"]

def test_mostrar_columnas_archivo_no_existe():
    columnas = mostrar_columnas("no_existe.csv")
    assert columnas == []


