from abc import ABC, abstractmethod

from app.application.dto.command import ActualizarPaisCommand, CrearPaisCommand
from app.application.dto.queries import ObtenerPaisPorIdQuery
from app.application.dto.response import PaisResponseDTO


class PaisUseCase(ABC):
    @abstractmethod
    def crear_pais(self, command: CrearPaisCommand) -> PaisResponseDTO:
        pass

    @abstractmethod
    def obtener_pais(self, query: ObtenerPaisPorIdQuery) -> PaisResponseDTO:
        pass

    @abstractmethod
    def listar_paises(self) -> list[PaisResponseDTO]:
        pass

    @abstractmethod
    def actualizar_pais(self, command: ActualizarPaisCommand) -> PaisResponseDTO:
        pass

    @abstractmethod
    def eliminar_pais(self, pais_id: int) -> None:
        pass