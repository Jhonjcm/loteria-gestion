import pytest
import os
from datetime import date
from src.repositorio import RepositorioLoteria
from src.servicio import ServicioLoteria


@pytest.fixture
def servicio(tmp_path):
    archivo = str(tmp_path / "test_loteria.json")
    repo = RepositorioLoteria(archivo=archivo)
    return ServicioLoteria(repo)


class TestRegistrar:
    def test_registrar_numero(self, servicio):
        n = servicio.registrar_numero("1234", "ABC", date(2026, 7, 1), 50000)
        assert n.id == 1
        assert n.numero == "1234"
        assert n.premio == 50000

    def test_registrar_duplicado(self, servicio):
        servicio.registrar_numero("1234", "ABC", date(2026, 7, 1))
        with pytest.raises(ValueError, match="Ya existe"):
            servicio.registrar_numero("1234", "ABC", date(2026, 8, 1))

    def test_registrar_misma_numero_diferente_serie(self, servicio):
        servicio.registrar_numero("1234", "ABC", date(2026, 7, 1))
        n = servicio.registrar_numero("1234", "XYZ", date(2026, 7, 1))
        assert n.id == 2


class TestActualizar:
    def test_actualizar_premio(self, servicio):
        servicio.registrar_numero("1234", "ABC", date(2026, 7, 1), 50000)
        actualizado = servicio.actualizar_numero(1, premio=100000)
        assert actualizado.premio == 100000

    def test_actualizar_ganador(self, servicio):
        servicio.registrar_numero("1234", "ABC", date(2026, 7, 1))
        actualizado = servicio.actualizar_numero(1, ganador=True)
        assert actualizado.ganador is True

    def test_actualizar_inexistente(self, servicio):
        resultado = servicio.actualizar_numero(999, premio=100)
        assert resultado is None


class TestBorrar:
    def test_borrar_existente(self, servicio):
        servicio.registrar_numero("1234", "ABC", date(2026, 7, 1))
        assert servicio.borrar_numero(1) is True
        assert servicio.listar_numeros() == []

    def test_borrar_inexistente(self, servicio):
        assert servicio.borrar_numero(999) is False


class TestListar:
    def test_listar_vacio(self, servicio):
        assert servicio.listar_numeros() == []

    def test_listar_multiples(self, servicio):
        servicio.registrar_numero("1234", "ABC", date(2026, 7, 1))
        servicio.registrar_numero("5678", "DEF", date(2026, 7, 2))
        numeros = servicio.listar_numeros()
        assert len(numeros) == 2

    def test_obtener_por_id(self, servicio):
        servicio.registrar_numero("1234", "ABC", date(2026, 7, 1))
        n = servicio.obtener_numero(1)
        assert n.numero == "1234"

    def test_obtener_inexistente(self, servicio):
        assert servicio.obtener_numero(999) is None
