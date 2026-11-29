from dataclasses import dataclass

from app.domain.value_objects import Continente, EnteroPositivo, TextoNoVacio


@dataclass
class Pais:
    id: int | None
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

    def __post_init__(self) -> None:
        self.nombre = TextoNoVacio(self.nombre, "nombre").valor
        self.presidente = TextoNoVacio(self.presidente, "presidente").valor
        self.continente = Continente(self.continente).valor
        self.nombre_himno = TextoNoVacio(self.nombre_himno, "nombre_himno").valor
        self.num_habitantes = EnteroPositivo(self.num_habitantes, "num_habitantes").valor
        self.num_departamentos = EnteroPositivo(
            self.num_departamentos, "num_departamentos"
        ).valor
        self.num_municipios = EnteroPositivo(self.num_municipios, "num_municipios").valor
        self.idioma_principal = TextoNoVacio(
            self.idioma_principal, "idioma_principal"
        ).valor
        self.num_universidades = EnteroPositivo(
            self.num_universidades, "num_universidades"
        ).valor
        self.tipo_democracia = TextoNoVacio(
            self.tipo_democracia, "tipo_democracia"
        ).valor