from dataclasses import dataclass


@dataclass
class LoginRequestDTO:
    username: str
    clave: str