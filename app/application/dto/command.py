from dataclasses import dataclass


@dataclass
class CrearUsuarioCommand:
    username: str
    nombre: str
    clave: str
    rol: str = "USER"


@dataclass
class ActualizarUsuarioCommand:
    usuario_id: int
    nombre: str | None = None
    clave: str | None = None
    rol: str | None = None


@dataclass
class CrearPaisCommand:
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


@dataclass
class ActualizarPaisCommand:
    pais_id: int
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