import pytest
from datetime import date
from src.modelo import NumeroLoteria
from src.repositorio import RepositorioLoteria


@pytest.fixture
def repo(tmp_path):
    return RepositorioLoteria(archivo=str(tmp_path / "test.json"))


class TestPersistencia:
    def test_guardar_y_cargar(self, tmp_path):
        archivo = str(tmp_path / "persist.json")
        repo1 = RepositorioLoteria(archivo=archivo)
        n = NumeroLoteria(numero="9999", serie="ZZZ", fecha_sorteo=date(2026, 12, 31), premio=1000000)
        repo1.registrar(n)

        repo2 = RepositorioLoteria(archivo=archivo)
        numeros = repo2.listar()
        assert len(numeros) == 1
        assert numeros[0].numero == "9999"
        assert numeros[0].premio == 1000000

    def test_registrar_asigna_id(self, repo):
        n = NumeroLoteria(numero="1111", serie="AAA", fecha_sorteo=date(2026, 1, 1))
        registrado = repo.registrar(n)
        assert registrado.id == 1

    def test_borrar_y_verificar(self, repo):
        n = NumeroLoteria(numero="1111", serie="AAA", fecha_sorteo=date(2026, 1, 1))
        repo.registrar(n)
        assert repo.borrar(1) is True
        assert repo.obtener(1) is None

    def test_actualizar_campo(self, repo):
        n = NumeroLoteria(numero="1111", serie="AAA", fecha_sorteo=date(2026, 1, 1))
        repo.registrar(n)
        actualizado = repo.actualizar(1, premio=500000)
        assert actualizado.premio == 500000
