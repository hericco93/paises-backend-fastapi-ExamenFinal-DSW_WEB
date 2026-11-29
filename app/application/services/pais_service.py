from app.application.dto.command import ActualizarPaisCommand, CrearPaisCommand
from app.application.dto.queries import ObtenerPaisPorIdQuery
from app.application.dto.response import PaisResponseDTO
from app.application.mappers.pais_mapper import PaisApplicationMapper
from app.application.ports.pais_use_case import PaisUseCase
from app.domain.exceptions import ConflictDomainException, NotFoundDomainException
from app.domain.ports.pais_repository_port import PaisRepositoryPort


class PaisService(PaisUseCase):
    def __init__(self, pais_repository: PaisRepositoryPort) -> None:
        self.pais_repository = pais_repository

    def crear_pais(self, command: CrearPaisCommand) -> PaisResponseDTO:
        existente = self.pais_repository.get_by_nombre(command.nombre)
        if existente:
            raise ConflictDomainException(
                f"Ya existe un pais registrado con el nombre '{command.nombre}'."
            )

        pais = PaisApplicationMapper.from_create_command(command)
        creado = self.pais_repository.create(pais)
        return PaisApplicationMapper.to_response(creado)

    def obtener_pais(self, query: ObtenerPaisPorIdQuery) -> PaisResponseDTO:
        pais = self.pais_repository.get_by_id(query.pais_id)
        if not pais:
            raise NotFoundDomainException(f"Pais con id {query.pais_id} no encontrado.")
        return PaisApplicationMapper.to_response(pais)

    def listar_paises(self) -> list[PaisResponseDTO]:
        paises = self.pais_repository.list_all()
        return [PaisApplicationMapper.to_response(p) for p in paises]

    def actualizar_pais(self, command: ActualizarPaisCommand) -> PaisResponseDTO:
        actual = self.pais_repository.get_by_id(command.pais_id)
        if not actual:
            raise NotFoundDomainException(
                f"Pais con id {command.pais_id} no encontrado."
            )

        otro = self.pais_repository.get_by_nombre(command.nombre)
        if otro and otro.id != command.pais_id:
            raise ConflictDomainException(
                f"Ya existe otro pais registrado con el nombre '{command.nombre}'."
            )

        pais_actualizado = PaisApplicationMapper.from_update_command(command)
        guardado = self.pais_repository.update(pais_actualizado)
        return PaisApplicationMapper.to_response(guardado)

    def eliminar_pais(self, pais_id: int) -> None:
        actual = self.pais_repository.get_by_id(pais_id)
        if not actual:
            raise NotFoundDomainException(f"Pais con id {pais_id} no encontrado.")
        self.pais_repository.delete(pais_id)