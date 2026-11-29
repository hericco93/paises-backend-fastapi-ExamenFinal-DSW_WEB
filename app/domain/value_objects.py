from dataclasses import dataclass

from app.domain.constants import CONTINENTES_VALIDOS
from app.domain.exceptions import ValidationDomainException


@dataclass(frozen=True)
class TextoNoVacio:
    valor: str
    campo: str

    def __post_init__(self) -> None:
        limpio = (self.valor or "").strip()
        if not limpio:
            raise ValidationDomainException(f"El campo '{self.campo}' no puede estar vacio.")
        object.__setattr__(self, "valor", limpio)


@dataclass(frozen=True)
class EnteroPositivo:
    valor: int
    campo: str

    def __post_init__(self) -> None:
        if self.valor is None or self.valor < 0:
            raise ValidationDomainException(
                f"El campo '{self.campo}' debe ser un numero entero mayor o igual a 0."
            )


@dataclass(frozen=True)
class Continente:
    valor: str

    def __post_init__(self) -> None:
        limpio = (self.valor or "").strip()
        if limpio not in CONTINENTES_VALIDOS:
            permitidos = ", ".join(sorted(CONTINENTES_VALIDOS))
            raise ValidationDomainException(
                f"Continente '{limpio}' no valido. Permitidos: {permitidos}."
            )
        object.__setattr__(self, "valor", limpio)