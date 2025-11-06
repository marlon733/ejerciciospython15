from ejercicio_5 import calcular_iva, actualizar_tasa_iva



def test_calcular_iva_con_tasa_por_defecto():
    # Tasa por defecto es 0.19
    assert calcular_iva(100) == 19.0
    assert calcular_iva(500) == 95.0
    assert calcular_iva(0) == 0.0



