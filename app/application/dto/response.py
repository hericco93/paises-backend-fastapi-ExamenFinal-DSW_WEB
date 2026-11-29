from dataclasses import dataclass


@dataclass
class UsuarioResponseDTO:
    id: int
    username: str
    nombre: str
    rol: str


@dataclass
class TokenResponseDTO:
    access_token: str
    token_type: str
    usuario: UsuarioResponseDTO


@dataclass
class PaisResponseDTO:
    id: int
    nombre: str
    presidente: str
    continente: str
    nombre_himno: str
    num_habitantes: int
    num_departamentos: int
    num_municipios: int
    idioma_principal: str
    num_universidades: int
    tipo_democracia: str