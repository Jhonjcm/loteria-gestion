from datetime import date
from typing import Optional

from src.modelo import NumeroLoteria
from src.repositorio import RepositorioLoteria


class ServicioLoteria:
    def __init__(self, repositorio: RepositorioLoteria):
        self._repo = repositorio

    def registrar_numero(
        self, numero: str, serie: str, fecha_sorteo: date, premio: float = 0.0
    ) -> NumeroLoteria:
        for existente in self._repo.listar():
            if existente.numero == numero and existente.serie == serie:
                raise ValueError(
                    f"Ya existe un número de lotería {numero} con serie {serie}."
                )
        nuevo = NumeroLoteria(numero=numero, serie=serie, fecha_sorteo=fecha_sorteo, premio=premio)
        return self._repo.registrar(nuevo)

    def actualizar_numero(self, id: int, **kwargs) -> Optional[NumeroLoteria]:
        return self._repo.actualizar(id, **kwargs)

    def borrar_numero(self, id: int) -> bool:
        return self._repo.borrar(id)

    def listar_numeros(self) -> list[NumeroLoteria]:
        return self._repo.listar()

    def obtener_numero(self, id: int) -> Optional[NumeroLoteria]:
        return self._repo.obtener(id)
