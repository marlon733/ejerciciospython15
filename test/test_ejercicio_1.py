from ejercicio_1 import imc, interpretar_imc
import pytest


def test_imc_valor_simple():
    assert imc(1.70, 60.0) == pytest.approx(60.0 / (1.70 * 1.70), rel=1e-9)


def test_interpretar_imc_bajo_peso():
    assert interpretar_imc(18.4) == "Bajo peso"


def test_interpretar_imc_peso_normal():
    assert interpretar_imc(22.0) == "Peso normal"


def test_interpretar_imc_sobrepeso_obesidad():
    assert interpretar_imc(27.0) == "Sobrepeso"
    assert interpretar_imc(31.0) == "Obesidad"
