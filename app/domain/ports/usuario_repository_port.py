from abc import ABC, abstractmethod

from app.domain.models.usuario import Usuario


class UsuarioRepositoryPort(ABC):
    @abstractmethod
    def create(self, usuario: Usuario) -> Usuario:
        pass

    @abstractmethod
    def get_by_id(self, usuario_id: int) -> Usuario | None:
        pass

    @abstractmethod
    def get_by_username(self, username: str) -> Usuario | None:
        pass

    @abstractmethod
    def list_all(self) -> list[Usuario]:
        pass

    @abstractmethod
    def update(self, usuario: Usuario) -> Usuario:
        pass

    @abstractmethod
    def delete(self, usuario_id: int) -> None:
        pass