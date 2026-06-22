import pytest
from datetime import date
from src.modelo import NumeroLoteria


class TestNumeroLoteria:
    def test_crear_numero_valido(self):
        n = NumeroLoteria(numero="1234", serie="ABC", fecha_sorteo=date(2026, 7, 1))
        assert n.numero == "1234"
        assert n.serie == "ABC"
        assert n.premio == 0.0
        assert n.ganador is False

    def test_numero_no_digitos(self):
        with pytest.raises(ValueError, match="solo dígitos"):
            NumeroLoteria(numero="12AB", serie="ABC", fecha_sorteo=date(2026, 7, 1))

    def test_numero_longitud_incorrecta(self):
        with pytest.raises(ValueError, match="4 dígitos"):
            NumeroLoteria(numero="123", serie="ABC", fecha_sorteo=date(2026, 7, 1))

    def test_serie_longitud_incorrecta(self):
        with pytest.raises(ValueError, match="3 caracteres"):
            NumeroLoteria(numero="1234", serie="AB", fecha_sorteo=date(2026, 7, 1))

    def test_premio_negativo(self):
        with pytest.raises(ValueError, match="negativo"):
            NumeroLoteria(numero="1234", serie="ABC", fecha_sorteo=date(2026, 7, 1), premio=-100)

    def test_numero_vacio(self):
        with pytest.raises(ValueError):
            NumeroLoteria(numero="", serie="ABC", fecha_sorteo=date(2026, 7, 1))

    def test_serie_vacia(self):
        with pytest.raises(ValueError):
            NumeroLoteria(numero="1234", serie="", fecha_sorteo=date(2026, 7, 1))
