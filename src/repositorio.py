import json
import os
from datetime import date
from typing import Optional

from src.modelo import NumeroLoteria


class RepositorioLoteria:
    def __init__(self, archivo: str = "datos_loteria.json"):
        self._archivo = archivo
        self._numeros: dict[int, NumeroLoteria] = {}
        self._siguiente_id = 1
        self._cargar()

    def _cargar(self):
        if not os.path.exists(self._archivo):
            return
        with open(self._archivo, "r", encoding="utf-8") as f:
            datos = json.load(f)
        for item in datos:
            n = NumeroLoteria(
                id=item["id"],
                numero=item["numero"],
                serie=item["serie"],
                fecha_sorteo=date.fromisoformat(item["fecha_sorteo"]),
                premio=item["premio"],
                ganador=item["ganador"],
            )
            self._numeros[n.id] = n
            if n.id >= self._siguiente_id:
                self._siguiente_id = n.id + 1

    def _guardar(self):
        datos = [
            {
                "id": n.id,
                "numero": n.numero,
                "serie": n.serie,
                "fecha_sorteo": n.fecha_sorteo.isoformat(),
                "premio": n.premio,
                "ganador": n.ganador,
            }
            for n in self._numeros.values()
        ]
        with open(self._archivo, "w", encoding="utf-8") as f:
            json.dump(datos, f, ensure_ascii=False, indent=2)

    def registrar(self, numero: NumeroLoteria) -> NumeroLoteria:
        numero.id = self._siguiente_id
        self._siguiente_id += 1
        self._numeros[numero.id] = numero
        self._guardar()
        return numero

    def obtener(self, id: int) -> Optional[NumeroLoteria]:
        return self._numeros.get(id)

    def listar(self) -> list[NumeroLoteria]:
        return list(self._numeros.values())

    def actualizar(self, id: int, **kwargs) -> Optional[NumeroLoteria]:
        numero = self._numeros.get(id)
        if not numero:
            return None
        for campo, valor in kwargs.items():
            if hasattr(numero, campo) and campo != "id":
                setattr(numero, campo, valor)
        numero.__post_init__()
        self._guardar()
        return numero

    def borrar(self, id: int) -> bool:
        if id not in self._numeros:
            return False
        del self._numeros[id]
        self._guardar()
        return True
