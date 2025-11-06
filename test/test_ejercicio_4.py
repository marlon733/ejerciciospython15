import pytest
from ejercicio_4 import aplicar_validador, email_valido, mayor_a_10, nombre_valido, pedir_opcion  # Cambia 'tu_modulo' al nombre de tu archivo
# Pruebas para aplicar_validador
def test_aplicar_validador_con_emails():
    datos = ["user@example.com", "invalid", "test@domain.org"]
    resultado = aplicar_validador(datos, email_valido)
    assert resultado == ["user@example.com", "test@domain.org"]
def test_aplicar_validador_con_numeros():
    datos = [5, 15, 8, 20]
    resultado = aplicar_validador(datos, mayor_a_10)
    assert resultado == [15, 20]
def test_aplicar_validador_con_nombres():
    datos = ["Ana", "123", "José María", "Ana@"]
    resultado = aplicar_validador(datos, nombre_valido)
    assert resultado == ["Ana", "José María"]
def test_aplicar_validador_lista_vacia():
    datos = []
    resultado = aplicar_validador(datos, email_valido)
    assert resultado == []

def test_email_invalido():
    assert email_valido("invalid") == False
    assert email_valido("user@") == False
    assert email_valido("@domain.com") == False
