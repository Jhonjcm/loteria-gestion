from dataclasses import dataclass, field
from datetime import date


@dataclass
class NumeroLoteria:
    numero: str
    serie: str
    fecha_sorteo: date
    premio: float = 0.0
    ganador: bool = False
    id: int = field(default=0)

    def __post_init__(self):
        if not self.numero or not self.numero.isdigit():
            raise ValueError("El número de lotería debe contener solo dígitos.")
        if len(self.numero) != 4:
            raise ValueError("El número de lotería debe tener exactamente 4 dígitos.")
        if not self.serie or len(self.serie) != 3:
            raise ValueError("La serie debe tener exactamente 3 caracteres.")
        if self.premio < 0:
            raise ValueError("El premio no puede ser negativo.")
