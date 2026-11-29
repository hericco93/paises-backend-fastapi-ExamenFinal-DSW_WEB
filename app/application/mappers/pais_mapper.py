from app.application.dto.command import ActualizarPaisCommand, CrearPaisCommand
from app.application.dto.response import PaisResponseDTO
from app.domain.models.pais import Pais


class PaisApplicationMapper:
    @staticmethod
    def from_create_command(cmd: CrearPaisCommand) -> Pais:
        return Pais(
            id=None,
            nombre=cmd.nombre,
            presidente=cmd.presidente,
            continente=cmd.continente,
            nombre_himno=cmd.nombre_himno,
            num_habitantes=cmd.num_habitantes,
            num_departamentos=cmd.num_departamentos,
            num_municipios=cmd.num_municipios,
            idioma_principal=cmd.idioma_principal,
            num_universidades=cmd.num_universidades,
            tipo_democracia=cmd.tipo_democracia,
        )

    @staticmethod
    def from_update_command(cmd: ActualizarPaisCommand) -> Pais:
        return Pais(
            id=cmd.pais_id,
            nombre=cmd.nombre,
            presidente=cmd.presidente,
            continente=cmd.continente,
            nombre_himno=cmd.nombre_himno,
            num_habitantes=cmd.num_habitantes,
            num_departamentos=cmd.num_departamentos,
            num_municipios=cmd.num_municipios,
            idioma_principal=cmd.idioma_principal,
            num_universidades=cmd.num_universidades,
            tipo_democracia=cmd.tipo_democracia,
        )

    @staticmethod
    def to_response(pais: Pais) -> PaisResponseDTO:
        return PaisResponseDTO(
            id=pais.id,
            nombre=pais.nombre,
            presidente=pais.presidente,
            continente=pais.continente,
            nombre_himno=pais.nombre_himno,
            num_habitantes=pais.num_habitantes,
            num_departamentos=pais.num_departamentos,
            num_municipios=pais.num_municipios,
            idioma_principal=pais.idioma_principal,
            num_universidades=pais.num_universidades,
            tipo_democracia=pais.tipo_democracia,
        )