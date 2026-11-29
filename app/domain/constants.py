from enum import Enum


class RolUsuario(str, Enum):
    ADMIN = "ADMIN"
    USER = "USER"


CONTINENTES_VALIDOS = {
    "America",
    "Europa",
    "Asia",
    "Africa",
    "Oceania",
    "Antartida",
}