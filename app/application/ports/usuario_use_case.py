from abc import ABC, abstractmethod

from app.application.dto.command import ActualizarUsuarioCommand, CrearUsuarioCommand
from app.application.dto.queries import ObtenerUsuarioPorIdQuery
from app.application.dto.response import UsuarioResponseDTO


class UsuarioUseCase(ABC):
    @abstractmethod
    def crear_usuario(self, command: CrearUsuarioCommand) -> UsuarioResponseDTO:
        pass

    @abstractmethod
    def obtener_usuario(self, query: ObtenerUsuarioPorIdQuery) -> UsuarioResponseDTO:
        pass

    @abstractmethod
    def listar_usuarios(self) -> list[UsuarioResponseDTO]:
        pass

    @abstractmethod
    def actualizar_usuario(self, command: ActualizarUsuarioCommand) -> UsuarioResponseDTO:
        pass

    @abstractmethod
    def eliminar_usuario(self, usuario_id: int) -> None:
        pass