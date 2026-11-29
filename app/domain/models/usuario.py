from dataclasses import dataclass

from app.domain.constants import RolUsuario
from app.domain.exceptions import ValidationDomainException
from app.domain.value_objects import TextoNoVacio


@dataclass
class Usuario:
    id: int | None
    username: str
    nombre: str
    clave: str
    rol: RolUsuario = RolUsuario.USER

    def __post_init__(self) -> None:
        self.username = TextoNoVacio(self.username, "username").valor
        self.nombre = TextoNoVacio(self.nombre, "nombre").valor
        self.clave = TextoNoVacio(self.clave, "clave").valor

        if isinstance(self.rol, str):
            try:
                self.rol = RolUsuario(self.rol.upper())
            except ValueError as exc:
                raise ValidationDomainException(
                    f"Rol '{self.rol}' no valido. Use ADMIN o USER."
                ) from exc