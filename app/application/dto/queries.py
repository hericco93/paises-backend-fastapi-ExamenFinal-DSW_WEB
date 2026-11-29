from dataclasses import dataclass


@dataclass
class ObtenerUsuarioPorIdQuery:
    usuario_id: int


@dataclass
class ObtenerPaisPorIdQuery:
    pais_id: int